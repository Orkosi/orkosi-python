# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The meta area of the API."""

from typing import Any

from .._base import Resource


class MetaResource(Resource):
    """The meta area of the API."""

    def openapi(self) -> Any:
        """This document.

        GET /openapi.json
        """
        return self._client.request("GET", "/openapi.json", auth=False)

    def health(self) -> Any:
        """API health.

        GET /health
        """
        return self._client.request("GET", "/health", auth=False)
