# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Model Context Protocol transport."""

from typing import Any

from .._base import Body, Resource


class McpResource(Resource):
    """Model Context Protocol transport."""

    def mcp_info(self) -> Any:
        """Transport note: this server answers POST only (no server-sent
        events).

        GET /mcp
        """
        return self._client.request("GET", "/mcp", auth=False)

    def mcp(self, body: Body) -> Any:
        """Model Context Protocol endpoint (Streamable HTTP, stateless).

        POST /mcp
        """
        return self._client.request("POST", "/mcp", body=body)
