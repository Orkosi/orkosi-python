# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The companies area of the API."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class CompaniesResource(Resource):
    """The companies area of the API."""

    def list_companies(self, query: Optional[Query] = None) -> Any:
        """List companies.

        GET /companies
        Query: limit, offset
        """
        return self._client.request("GET", "/companies", query=query)

    def create_company(self, body: Body) -> Any:
        """Create a company.

        POST /companies
        """
        return self._client.request("POST", "/companies", body=body)

    def get_company(self, id: PathValue) -> Any:
        """Get a company.

        GET /companies/{id}
        """
        return self._client.request("GET", f"/companies/{encode(id)}")

    def list_company_members(self, id: PathValue) -> Any:
        """List members.

        GET /companies/{id}/members
        """
        return self._client.request("GET", f"/companies/{encode(id)}/members")

    def add_company_member(self, id: PathValue, body: Body) -> Any:
        """Add a member.

        POST /companies/{id}/members
        """
        return self._client.request(
            "POST", f"/companies/{encode(id)}/members", body=body
        )

    def remove_company_member(self, id: PathValue, user_id: PathValue) -> Any:
        """Remove a member.

        DELETE /companies/{id}/members/{userId}
        """
        return self._client.request(
            "DELETE", f"/companies/{encode(id)}/members/{encode(user_id)}"
        )
