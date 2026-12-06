# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The billing area of the API."""

from typing import Any, Optional

from .._base import Body, Query, Resource


class BillingResource(Resource):
    """The billing area of the API."""

    def costs(self) -> Any:
        """Spend summary of the workspace.

        GET /costs
        """
        return self._client.request("GET", "/costs")

    def get_credits(self) -> Any:
        """Credit balance of the workspace.

        GET /credits
        """
        return self._client.request("GET", "/credits")

    def get_credits_ledger(self, query: Optional[Query] = None) -> Any:
        """Credit charges of the last days, per task.

        GET /credits/ledger
        Query: days, limit
        """
        return self._client.request("GET", "/credits/ledger", query=query)

    def create_payment_link(self, body: Optional[Body] = None) -> Any:
        """A payment link for the person: the plan, or a credit pack.

        POST /billing/payment-link
        """
        return self._client.request("POST", "/billing/payment-link", body=body)
