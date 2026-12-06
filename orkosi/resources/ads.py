# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Ads: campaigns, ad sets, ads and creatives, put live on Meta."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class AdsResource(Resource):
    """Ads: campaigns, ad sets, ads and creatives, put live on Meta."""

    def list_ad_accounts(self) -> Any:
        """The ad accounts a campaign can run on.

        GET /ads/accounts
        """
        return self._client.request("GET", "/ads/accounts")

    def list_ad_objectives(self) -> Any:
        """The objectives a campaign can have.

        GET /ads/objectives
        """
        return self._client.request("GET", "/ads/objectives")

    def search_ad_targeting(self, query: Optional[Query] = None) -> Any:
        """Find interests or places to target.

        GET /ads/targeting/search
        Query: q, type, country, limit
        """
        return self._client.request(
            "GET", "/ads/targeting/search", query=query
        )

    def list_ad_campaigns(self, query: Optional[Query] = None) -> Any:
        """The campaigns of the workspace, newest first.

        GET /ads/campaigns
        Query: limit, offset, status, product, provider
        """
        return self._client.request("GET", "/ads/campaigns", query=query)

    def create_ad_campaign(self, body: Body) -> Any:
        """Create a campaign as a draft.

        POST /ads/campaigns
        """
        return self._client.request("POST", "/ads/campaigns", body=body)

    def get_ad_campaign(self, id: PathValue) -> Any:
        """One campaign with its ad sets and ads.

        GET /ads/campaigns/{id}
        """
        return self._client.request("GET", f"/ads/campaigns/{encode(id)}")

    def update_ad_campaign(self, id: PathValue, body: Body) -> Any:
        """Change a campaign.

        PATCH /ads/campaigns/{id}
        """
        return self._client.request(
            "PATCH", f"/ads/campaigns/{encode(id)}", body=body
        )

    def delete_ad_campaign(self, id: PathValue) -> Any:
        """Remove a campaign.

        DELETE /ads/campaigns/{id}
        """
        return self._client.request("DELETE", f"/ads/campaigns/{encode(id)}")

    def publish_ad_campaign(self, id: PathValue, body: Body) -> Any:
        """Put a campaign live on Meta: real spend starts.

        POST /ads/campaigns/{id}/publish
        """
        return self._client.request(
            "POST", f"/ads/campaigns/{encode(id)}/publish", body=body
        )

    def pause_ad_campaign(self, id: PathValue) -> Any:
        """Pause a live campaign: the spend stops.

        POST /ads/campaigns/{id}/pause
        """
        return self._client.request(
            "POST", f"/ads/campaigns/{encode(id)}/pause"
        )

    def resume_ad_campaign(self, id: PathValue, body: Body) -> Any:
        """Resume a paused campaign: the spend starts again.

        POST /ads/campaigns/{id}/resume
        """
        return self._client.request(
            "POST", f"/ads/campaigns/{encode(id)}/resume", body=body
        )

    def get_ad_campaign_metrics(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """Impressions, reach, clicks, conversions and spend of a campaign.

        GET /ads/campaigns/{id}/metrics
        Query: from, to, granularity
        """
        return self._client.request(
            "GET", f"/ads/campaigns/{encode(id)}/metrics", query=query
        )

    def list_ad_sets(self, id: PathValue) -> Any:
        """The ad sets of a campaign.

        GET /ads/campaigns/{id}/adsets
        """
        return self._client.request(
            "GET", f"/ads/campaigns/{encode(id)}/adsets"
        )

    def create_ad_set(self, id: PathValue, body: Body) -> Any:
        """Add an ad set: an audience and its budget.

        POST /ads/campaigns/{id}/adsets
        """
        return self._client.request(
            "POST", f"/ads/campaigns/{encode(id)}/adsets", body=body
        )

    def update_ad_set(
        self, id: PathValue, set_id: PathValue, body: Body
    ) -> Any:
        """Change an ad set.

        PATCH /ads/campaigns/{id}/adsets/{setId}
        """
        return self._client.request(
            "PATCH",
            f"/ads/campaigns/{encode(id)}/adsets/{encode(set_id)}",
            body=body,
        )

    def delete_ad_set(self, id: PathValue, set_id: PathValue) -> Any:
        """Remove an ad set.

        DELETE /ads/campaigns/{id}/adsets/{setId}
        """
        return self._client.request(
            "DELETE", f"/ads/campaigns/{encode(id)}/adsets/{encode(set_id)}"
        )

    def list_ads(self, id: PathValue) -> Any:
        """The ads of a campaign.

        GET /ads/campaigns/{id}/ads
        """
        return self._client.request("GET", f"/ads/campaigns/{encode(id)}/ads")

    def create_ad(self, id: PathValue, body: Body) -> Any:
        """Add an ad: a creative shown to an ad set.

        POST /ads/campaigns/{id}/ads
        """
        return self._client.request(
            "POST", f"/ads/campaigns/{encode(id)}/ads", body=body
        )

    def update_ad(self, id: PathValue, ad_id: PathValue, body: Body) -> Any:
        """Change an ad.

        PATCH /ads/campaigns/{id}/ads/{adId}
        """
        return self._client.request(
            "PATCH",
            f"/ads/campaigns/{encode(id)}/ads/{encode(ad_id)}",
            body=body,
        )

    def delete_ad(self, id: PathValue, ad_id: PathValue) -> Any:
        """Remove an ad.

        DELETE /ads/campaigns/{id}/ads/{adId}
        """
        return self._client.request(
            "DELETE", f"/ads/campaigns/{encode(id)}/ads/{encode(ad_id)}"
        )

    def list_ad_creatives(self, query: Optional[Query] = None) -> Any:
        """The creatives of the workspace: the text and picture of an ad.

        GET /ads/creatives
        Query: limit, offset, product, status
        """
        return self._client.request("GET", "/ads/creatives", query=query)

    def create_ad_creative(self, body: Body) -> Any:
        """Add a creative from text and a picture or video you already have.

        POST /ads/creatives
        """
        return self._client.request("POST", "/ads/creatives", body=body)

    def get_ad_creative(self, id: PathValue) -> Any:
        """One creative.

        GET /ads/creatives/{id}
        """
        return self._client.request("GET", f"/ads/creatives/{encode(id)}")

    def update_ad_creative(self, id: PathValue, body: Body) -> Any:
        """Change a creative.

        PATCH /ads/creatives/{id}
        """
        return self._client.request(
            "PATCH", f"/ads/creatives/{encode(id)}", body=body
        )

    def delete_ad_creative(self, id: PathValue) -> Any:
        """Remove a creative.

        DELETE /ads/creatives/{id}
        """
        return self._client.request("DELETE", f"/ads/creatives/{encode(id)}")

    def get_ads_overview(self, query: Optional[Query] = None) -> Any:
        """Every campaign added up: totals, the daily series and the campaigns.

        GET /ads/metrics/overview
        Query: from, to, product
        """
        return self._client.request(
            "GET", "/ads/metrics/overview", query=query
        )

    def get_ads_budget(self, query: Optional[Query] = None) -> Any:
        """Pacing per campaign: budget, spent, share of the cap, projected
        spend and alerts.

        GET /ads/budget
        Query: from, to, product
        """
        return self._client.request("GET", "/ads/budget", query=query)
