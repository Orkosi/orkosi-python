# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The protocols area of the API."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class ProtocolsResource(Resource):
    """The protocols area of the API."""

    def list_protocols(self, query: Optional[Query] = None) -> Any:
        """List protocols.

        GET /protocols
        Query: limit, offset
        """
        return self._client.request("GET", "/protocols", query=query)

    def create_protocol(self, body: Body) -> Any:
        """Create a protocol.

        POST /protocols
        """
        return self._client.request("POST", "/protocols", body=body)

    def get_protocol(self, id: PathValue) -> Any:
        """Get a protocol.

        GET /protocols/{id}
        """
        return self._client.request("GET", f"/protocols/{encode(id)}")

    def run_protocol(self, id: PathValue, body: Optional[Body] = None) -> Any:
        """Run a protocol.

        POST /protocols/{id}/run
        """
        return self._client.request(
            "POST", f"/protocols/{encode(id)}/run", body=body
        )
