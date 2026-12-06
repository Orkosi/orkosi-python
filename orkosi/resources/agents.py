# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The agents area of the API."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class AgentsResource(Resource):
    """The agents area of the API."""

    def list_agents(self, query: Optional[Query] = None) -> Any:
        """List agents.

        GET /agents
        Query: limit, offset
        """
        return self._client.request("GET", "/agents", query=query)

    def create_agent(self, body: Body) -> Any:
        """Create a agent.

        POST /agents
        """
        return self._client.request("POST", "/agents", body=body)

    def get_agent(self, id: PathValue) -> Any:
        """Get a agent.

        GET /agents/{id}
        """
        return self._client.request("GET", f"/agents/{encode(id)}")

    def update_agent(self, id: PathValue, body: Body) -> Any:
        """Update a agent.

        PATCH /agents/{id}
        """
        return self._client.request(
            "PATCH", f"/agents/{encode(id)}", body=body
        )

    def delete_agent(self, id: PathValue) -> Any:
        """Archive a agent.

        DELETE /agents/{id}
        """
        return self._client.request("DELETE", f"/agents/{encode(id)}")
