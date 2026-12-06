# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Free utilities that run without credits: SEO, text, data, developer,
business.
"""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class ToolsResource(Resource):
    """Free utilities that run without credits: SEO, text, data, developer,
    business.
    """

    def list_free_tools(self, query: Optional[Query] = None) -> Any:
        """The free tools an agent can run, with their input schema.

        GET /tools
        Query: lang
        """
        return self._client.request("GET", "/tools", query=query, auth=False)

    def run_free_tool(
        self, slug: PathValue, body: Body, query: Optional[Query] = None
    ) -> Any:
        """Run one free tool.

        POST /tools/{slug}/run
        Query: lang
        """
        return self._client.request(
            "POST", f"/tools/{encode(slug)}/run", body=body, query=query
        )
