"""The Orkosi client: one call to the API, its key, its errors, its retries."""

import json
import math
import os
import socket
import time
from http import HTTPStatus
from typing import Any, Callable, Dict, List, Mapping, Optional, Tuple
from urllib.parse import urlencode, urlsplit

from ._base import Query
from ._version import VERSION
from .errors import OrkosiConnectionError, OrkosiError
from .resources import Resources
from .transport import Transport, UrllibTransport

DEFAULT_ORIGIN = "https://orkosi.com"
API_PREFIX = "/api/v1/public"
# Answers that mean "not processed, try again": the rate limit, and a gateway
# that did not reach the API.
RETRY_ALWAYS = frozenset({429})
RETRY_WHEN_SAFE = frozenset({502, 503, 504})
MAX_RETRY_WAIT = 30.0

_TIMEOUTS = (TimeoutError, socket.timeout)


def api_base(origin: str) -> str:
    """The address of the API from a server address.

    https://orkosi.com becomes https://orkosi.com/api/v1/public; an address
    that already ends with the prefix is kept.
    """
    clean = str(origin).rstrip("/")
    if urlsplit(clean).scheme not in ("http", "https"):
        raise ValueError(
            f"The server address must start with http:// or https://: {clean}"
        )
    return clean if clean.endswith(API_PREFIX) else clean + API_PREFIX


def _is_scalar(value: Any) -> bool:
    return isinstance(value, (str, int, float, bool))


def _text(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)


def _json(value: Any) -> str:
    return json.dumps(value, separators=(",", ":"), ensure_ascii=False)


def query_string(query: Optional[Query]) -> str:
    """Query parameters as the API reads them.

    A value that is None is left out, a boolean is true or false, a list of
    scalars repeats the key, and anything else (a dict, a list of dicts) is
    sent as one JSON string.
    """
    pairs: List[Tuple[str, str]] = []
    for key, value in (query or {}).items():
        if value is None:
            continue
        if isinstance(value, (list, tuple)) and all(map(_is_scalar, value)):
            pairs.extend((str(key), _text(item)) for item in value)
        else:
            text = _text(value) if _is_scalar(value) else _json(value)
            pairs.append((str(key), text))
    encoded = urlencode(pairs)
    return f"?{encoded}" if encoded else ""


def retry_wait(headers: Optional[Mapping[str, str]], attempt: int) -> float:
    """Seconds to wait before the next attempt.

    The Retry-After header when it is a number of seconds, else 0.5 s
    doubling with each attempt; never more than 30 s.
    """
    header = headers.get("retry-after") if headers else None
    try:
        seconds = float(header) if header else math.nan
    except ValueError:
        seconds = math.nan
    wait = seconds if math.isfinite(seconds) else 0.5 * 2**attempt
    return min(max(wait, 0.0), MAX_RETRY_WAIT)


class Orkosi(Resources):
    """The client of the Orkosi API.

    One attribute per area of the API (``account``, ``products``, ``tasks``,
    ``social``, ``ads`` and more), one method per route. Every method returns
    the parsed JSON answer as the API sent it.

    :param api_key: the API key (ak_...). Defaults to the ORKOSI_API_KEY
        environment variable.
    :param base_url: the server address. Defaults to ORKOSI_API_URL, then
        https://orkosi.com. ``/api/v1/public`` is appended unless the address
        already ends with it.
    :param timeout: seconds one attempt may wait for the server.
    :param max_retries: repeats after a rate limit (any call), or after an
        unreachable gateway or a network failure (GET only).
    :param transport: a callable that sends one request, to use instead of
        urllib: ``transport(method, url, headers, body, timeout)`` returns
        ``(status, headers, body_bytes)``.
    :param sleep: the function that waits between attempts.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = 60.0,
        max_retries: int = 2,
        transport: Optional[Transport] = None,
        sleep: Callable[[float], Any] = time.sleep,
    ) -> None:
        env = os.environ
        self.api_key = api_key or env.get("ORKOSI_API_KEY") or None
        self.base_url = api_base(
            base_url or env.get("ORKOSI_API_URL") or DEFAULT_ORIGIN
        )
        self.timeout = timeout
        self.max_retries = max_retries
        self._transport: Transport = transport or UrllibTransport()
        self._sleep = sleep
        self._bind_resources(self)

    def request(
        self,
        method: str,
        path: str,
        query: Optional[Query] = None,
        body: Any = None,
        *,
        auth: bool = True,
    ) -> Any:
        """One call to the API.

        The generated methods use it; it is also the way to reach a route
        this version of the library does not name yet.

        :param method: GET, POST, PATCH, PUT or DELETE.
        :param path: the route under /api/v1/public, for example /products.
        :param query: the query parameters.
        :param body: the JSON to send.
        :param auth: False for the routes that take no key (signup, health).
        :returns: the parsed JSON answer, or None when it has no content.
        :raises OrkosiError: the API answered with a status outside 2xx.
        :raises OrkosiConnectionError: no answer arrived.
        """
        method = method.upper()
        if auth and not self.api_key:
            raise OrkosiError(
                "No API key: pass api_key or set ORKOSI_API_KEY. See "
                "https://orkosi.com/docs/ai-agents for how to get one.",
                code="NO_API_KEY",
            )
        url = self.base_url + path + query_string(query)
        headers: Dict[str, str] = {
            "Accept": "application/json",
            "User-Agent": f"orkosi-python/{VERSION}",
        }
        if auth:
            headers["Authorization"] = f"Bearer {self.api_key}"
        data: Optional[bytes] = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = _json(body).encode("utf-8")

        attempt = 0
        while True:
            last = attempt >= self.max_retries
            try:
                answer = self._transport(
                    method, url, dict(headers), data, self.timeout
                )
            except Exception as cause:
                # A request that never got an answer is repeated only when
                # repeating it cannot act twice.
                if method == "GET" and not last:
                    self._wait(retry_wait(None, attempt))
                    attempt += 1
                    continue
                why = _why(cause, self.timeout)
                raise OrkosiConnectionError(
                    f"{method} {path}: {why}"
                ) from cause
            status = answer[0]
            answer_headers = {
                str(k).lower(): str(v) for k, v in answer[1].items()
            }
            retryable = status in RETRY_ALWAYS or (
                method == "GET" and status in RETRY_WHEN_SAFE
            )
            if retryable and not last:
                self._wait(retry_wait(answer_headers, attempt))
                attempt += 1
                continue
            return _read_answer(
                status, answer_headers, answer[2], method, path
            )

    def _wait(self, seconds: float) -> None:
        if seconds > 0:
            self._sleep(seconds)


def _why(cause: BaseException, timeout: float) -> str:
    reason = getattr(cause, "reason", None)
    if isinstance(cause, _TIMEOUTS) or isinstance(reason, _TIMEOUTS):
        return f"no answer within {timeout:g} s"
    return str(reason or cause) or type(cause).__name__


def _parse_json(text: str) -> Any:
    """The JSON of an answer, or None when it is empty or not JSON."""
    if not text:
        return None
    try:
        return json.loads(text)
    except ValueError:
        return None


def _phrase(status: int) -> str:
    try:
        return HTTPStatus(status).phrase
    except ValueError:
        return ""


def _read_answer(
    status: int, headers: Mapping[str, str], raw: bytes, method: str, path: str
) -> Any:
    text = raw.decode("utf-8", errors="replace") if raw else ""
    parsed = _parse_json(text)
    if 200 <= status < 300:
        return parsed
    # The public API answers { error, code }; a gateway in front of it may
    # answer { error: { message, code } } or plain text.
    fields = parsed if isinstance(parsed, dict) else {}
    error = fields.get("error")
    nested = error if isinstance(error, dict) else {}
    message = (
        nested.get("message")
        or (error if isinstance(error, str) else "")
        or _phrase(status)
        or "request failed"
    )
    raise OrkosiError(
        f"{method} {path}: {status} {message}",
        status=status,
        code=nested.get("code") or fields.get("code") or None,
        body=text if parsed is None else parsed,
        request_id=headers.get("x-request-id"),
    )
