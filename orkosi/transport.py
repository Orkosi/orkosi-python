"""How a request leaves: urllib from the standard library, or your own."""

import os
import ssl
import sys
import urllib.error
import urllib.request
from typing import Any, Callable, List, Mapping, Optional, Tuple
from urllib.parse import urlsplit

#: What a transport answers: the status, the headers and the raw body.
Answer = Tuple[int, Mapping[str, str], bytes]
#: Sends one request and returns its answer whatever the status:
#: ``transport(method, url, headers, body, timeout_seconds)``. It raises when
#: no answer arrives.
Transport = Callable[
    [str, str, Mapping[str, str], Optional[bytes], float], Answer
]


#: Where macOS keeps the root certificates its own tools trust.
MACOS_ROOTS = "/etc/ssl/cert.pem"


def https_context() -> Optional[ssl.SSLContext]:
    """A context for the one setup where Python has no root certificates.

    The python.org build for macOS trusts nothing until its "Install
    Certificates" step has run, and every HTTPS call fails with
    CERTIFICATE_VERIFY_FAILED. There, and only there, the roots of macOS are
    loaded; the certificate and the host name are verified as always.
    Everywhere else the answer is None: Python's own default applies.
    """
    if sys.platform != "darwin" or not os.path.isfile(MACOS_ROOTS):
        return None
    paths = ssl.get_default_verify_paths()
    if paths.cafile or paths.capath:
        return None
    context = ssl.create_default_context()
    if context.cert_store_stats()["x509_ca"]:
        return None
    context.load_verify_locations(cafile=MACOS_ROOTS)
    context.set_alpn_protocols(["http/1.1"])
    return context


class _Redirects(urllib.request.HTTPRedirectHandler):
    """Follows a redirect, and keeps the API key away from another host."""

    def redirect_request(
        self, req: Any, fp: Any, code: Any, msg: Any, headers: Any, newurl: str
    ) -> Any:
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            old_url, new_url = urlsplit(req.full_url), urlsplit(newurl)
            same_host = old_url.netloc.lower() == new_url.netloc.lower()
            downgrade = old_url.scheme == "https" and new_url.scheme != "https"
            if not same_host or downgrade:
                new.remove_header("Authorization")
        return new


class UrllibTransport:
    """The default transport: urllib from the standard library."""

    def __init__(self) -> None:
        handlers: List[Any] = [_Redirects]
        context = https_context()
        if context is not None:
            handlers.append(urllib.request.HTTPSHandler(context=context))
        self._opener = urllib.request.build_opener(*handlers)

    def __call__(
        self,
        method: str,
        url: str,
        headers: Mapping[str, str],
        body: Optional[bytes],
        timeout: float,
    ) -> Answer:
        request = urllib.request.Request(
            url, data=body, headers=dict(headers), method=method
        )
        try:
            with self._opener.open(request, timeout=timeout) as response:
                answered = dict(response.headers.items())
                return response.status, answered, response.read()
        except urllib.error.HTTPError as answer:
            # urllib raises for a status outside 2xx; it is still an answer.
            with answer:
                return answer.code, dict(answer.headers.items()), answer.read()
