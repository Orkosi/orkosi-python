# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The runs area of the API."""

from typing import Any, Optional

from .._base import PathValue, Query, Resource, encode


class RunsResource(Resource):
    """The runs area of the API."""

    def list_runs(self, query: Optional[Query] = None) -> Any:
        """List agent runs.

        GET /runs
        Query: limit, offset
        """
        return self._client.request("GET", "/runs", query=query)

    def get_run(self, id: PathValue) -> Any:
        """Get an agent run.

        GET /runs/{id}
        """
        return self._client.request("GET", f"/runs/{encode(id)}")
