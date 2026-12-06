# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Brand radar: what is said about a business on the web, Reddit, X and
elsewhere, which mentions are harmful, and who is behind each website.
"""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class RadarResource(Resource):
    """Brand radar: what is said about a business on the web, Reddit, X and
    elsewhere, which mentions are harmful, and who is behind each website.
    """

    def get_brand_radar(self, query: Optional[Query] = None) -> Any:
        """The brand radar of one product.

        GET /radar
        Query: product_slug
        """
        return self._client.request("GET", "/radar", query=query)

    def save_brand_radar_monitor(self, body: Body) -> Any:
        """Set the brand radar up for a product, or change what it watches.

        PUT /radar/monitor
        """
        return self._client.request("PUT", "/radar/monitor", body=body)

    def list_brand_radar_monitors(self) -> Any:
        """Every monitor of the workspace.

        GET /radar/monitors
        """
        return self._client.request("GET", "/radar/monitors")

    def get_brand_radar_monitor(self, id: PathValue) -> Any:
        """One monitor: figures, last scans, the watched website.

        GET /radar/monitors/{id}
        """
        return self._client.request("GET", f"/radar/monitors/{encode(id)}")

    def list_brand_radar_scans(self, id: PathValue) -> Any:
        """The last scans of a monitor.

        GET /radar/monitors/{id}/scans
        """
        return self._client.request(
            "GET", f"/radar/monitors/{encode(id)}/scans"
        )

    def start_brand_radar_scan(self, id: PathValue) -> Any:
        """Start a scan now.

        POST /radar/monitors/{id}/scans
        """
        return self._client.request(
            "POST", f"/radar/monitors/{encode(id)}/scans"
        )

    def list_brand_radar_mentions(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """The mentions a monitor holds.

        GET /radar/monitors/{id}/mentions
        Query: source, sentiment, harmful, status, q, limit, offset
        """
        return self._client.request(
            "GET", f"/radar/monitors/{encode(id)}/mentions", query=query
        )

    def get_brand_radar_own_site(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """What the watched website shows to the outside.

        GET /radar/monitors/{id}/site
        Query: fresh
        """
        return self._client.request(
            "GET", f"/radar/monitors/{encode(id)}/site", query=query
        )

    def get_brand_radar_mention(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """One mention with what is known about its website.

        GET /radar/mentions/{id}
        Query: fresh
        """
        return self._client.request(
            "GET", f"/radar/mentions/{encode(id)}", query=query
        )

    def update_brand_radar_mention(self, id: PathValue, body: Body) -> Any:
        """Mark a mention reviewed, dismissed or new again.

        PATCH /radar/mentions/{id}
        """
        return self._client.request(
            "PATCH", f"/radar/mentions/{encode(id)}", body=body
        )

    def create_brand_radar_mention_task(self, id: PathValue) -> Any:
        """Hand a mention to the product’s agents as a task.

        POST /radar/mentions/{id}/task
        """
        return self._client.request(
            "POST", f"/radar/mentions/{encode(id)}/task"
        )
