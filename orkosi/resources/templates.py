# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The templates area of the API."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class TemplatesResource(Resource):
    """The templates area of the API."""

    def list_templates(self, query: Optional[Query] = None) -> Any:
        """List templates.

        GET /templates
        Query: limit, offset
        """
        return self._client.request("GET", "/templates", query=query)

    def create_template(self, body: Body) -> Any:
        """Create a template.

        POST /templates
        """
        return self._client.request("POST", "/templates", body=body)

    def get_template(self, id: PathValue) -> Any:
        """Get a template.

        GET /templates/{id}
        """
        return self._client.request("GET", f"/templates/{encode(id)}")

    def update_template(self, id: PathValue, body: Body) -> Any:
        """Update a template.

        PATCH /templates/{id}
        """
        return self._client.request(
            "PATCH", f"/templates/{encode(id)}", body=body
        )

    def delete_template(self, id: PathValue) -> Any:
        """Archive a template.

        DELETE /templates/{id}
        """
        return self._client.request("DELETE", f"/templates/{encode(id)}")
