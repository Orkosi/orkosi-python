"""What the generated modules under orkosi/resources/ are built on."""

from typing import Any, Mapping, Optional, Protocol, Union
from urllib.parse import quote

#: A value placed in the route: an id or a slug.
PathValue = Union[str, int]
#: Query parameters: scalars, lists of scalars (the key is repeated), and
#: anything else, which is sent as one JSON string.
Query = Mapping[str, Any]
#: A JSON request body.
Body = Mapping[str, Any]


class Requester(Protocol):
    """Anything that can make one call to the API: the client."""

    def request(
        self,
        method: str,
        path: str,
        query: Optional[Query] = None,
        body: Any = None,
        *,
        auth: bool = True,
    ) -> Any:
        """One call to the API; the parsed JSON answer."""


class Resource:
    """One area of the API. Its methods are generated, one per route."""

    def __init__(self, client: Requester) -> None:
        self._client = client


def encode(value: PathValue) -> str:
    """A value of the route, percent-encoded so it stays one segment."""
    return quote(str(value), safe="")
