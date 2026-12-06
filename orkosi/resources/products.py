# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The products (apps, sites, SaaS) of the workspace."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class ProductsResource(Resource):
    """The products (apps, sites, SaaS) of the workspace."""

    def list_products(self, query: Optional[Query] = None) -> Any:
        """List products.

        GET /products
        Query: limit, offset, status
        """
        return self._client.request("GET", "/products", query=query)

    def create_product(self, body: Body) -> Any:
        """Create a product.

        POST /products
        """
        return self._client.request("POST", "/products", body=body)

    def get_product(self, id: PathValue) -> Any:
        """Get a product.

        GET /products/{id}
        """
        return self._client.request("GET", f"/products/{encode(id)}")

    def update_product(self, id: PathValue, body: Body) -> Any:
        """Rename, describe, pause, resume or archive a product.

        PATCH /products/{id}
        """
        return self._client.request(
            "PATCH", f"/products/{encode(id)}", body=body
        )

    def archive_product(self, id: PathValue) -> Any:
        """Archive a product (nothing is deleted).

        DELETE /products/{id}
        """
        return self._client.request("DELETE", f"/products/{encode(id)}")

    def get_product_status(self, id: PathValue) -> Any:
        """Status of a product: hosting environments, latest builds/deploys and
        tasks.

        GET /products/{id}/status
        """
        return self._client.request("GET", f"/products/{encode(id)}/status")

    def get_product_analytics(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """Analytics of a product: visitors, visits, pageviews, bounce rate,
        visit duration and the chart.

        GET /products/{id}/analytics
        Query: period, date, from, to, tz, interval, compare, filters
        """
        return self._client.request(
            "GET", f"/products/{encode(id)}/analytics", query=query
        )

    def get_product_analytics_breakdown(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """Analytics of a product grouped by one dimension (pages, sources,
        countries, devices, events…).

        GET /products/{id}/analytics/breakdown
        Query: dimension, period, date, from, to, tz, interval, compare,
            filters, limit, offset, search
        """
        return self._client.request(
            "GET", f"/products/{encode(id)}/analytics/breakdown", query=query
        )

    def get_product_revenue_sources(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """Revenue of a product by source: which channel the visitors,
        sign-ups, customers and revenue came from.

        GET /products/{id}/revenue-sources
        Query: range, by, model
        """
        return self._client.request(
            "GET", f"/products/{encode(id)}/revenue-sources", query=query
        )
