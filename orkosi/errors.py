"""The errors a call to the Orkosi API can raise."""

from typing import Any, Optional


class OrkosiError(Exception):
    """The API answered with a status outside 2xx."""

    def __init__(
        self,
        message: str,
        *,
        status: int = 0,
        code: Optional[str] = None,
        body: Any = None,
        request_id: Optional[str] = None,
    ) -> None:
        super().__init__(message)
        #: What went wrong: "GET /products/9: 404 Product not found".
        self.message = message
        #: The HTTP status, 0 when no answer arrived.
        self.status = status
        #: The stable code of the API, for example NOT_FOUND.
        self.code = code
        #: The parsed answer as the API sent it; its text when not JSON.
        self.body = body
        #: The X-Request-Id of the answer, to quote when asking for support.
        self.request_id = request_id


class OrkosiConnectionError(OrkosiError):
    """No answer arrived: the network failed or the server took too long.

    The failure underneath is the ``__cause__`` of the error.
    """

    def __init__(self, message: str) -> None:
        super().__init__(message, status=0, code="CONNECTION_ERROR")
