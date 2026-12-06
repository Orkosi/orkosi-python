# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Social publishing: write, schedule and publish posts on the connected
accounts.
"""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class SocialResource(Resource):
    """Social publishing: write, schedule and publish posts on the connected
    accounts.
    """

    def list_social_accounts(self) -> Any:
        """The social accounts connected to the workspace.

        GET /social/accounts
        """
        return self._client.request("GET", "/social/accounts")

    def list_social_platforms(self) -> Any:
        """Every network a post can go to and what a post may contain on it.

        GET /social/platforms
        """
        return self._client.request("GET", "/social/platforms")

    def get_social_capabilities(self) -> Any:
        """Which networks take a first comment or a thread, and the limits of a
        thread part.

        GET /social/capabilities
        """
        return self._client.request("GET", "/social/capabilities")

    def list_social_posts(self, query: Optional[Query] = None) -> Any:
        """The posts of the workspace, newest first.

        GET /social/posts
        Query: limit, offset, status, product, from, to
        """
        return self._client.request("GET", "/social/posts", query=query)

    def create_social_post(self, body: Body) -> Any:
        """Create a post: a draft, a scheduled post, or published now.

        POST /social/posts
        """
        return self._client.request("POST", "/social/posts", body=body)

    def get_social_post(self, id: PathValue) -> Any:
        """One post with its outcome on each network.

        GET /social/posts/{id}
        """
        return self._client.request("GET", f"/social/posts/{encode(id)}")

    def update_social_post(self, id: PathValue, body: Body) -> Any:
        """Edit or (re)schedule a draft, scheduled or failed post.

        PATCH /social/posts/{id}
        """
        return self._client.request(
            "PATCH", f"/social/posts/{encode(id)}", body=body
        )

    def delete_social_post(self, id: PathValue) -> Any:
        """Remove a post from the workspace.

        DELETE /social/posts/{id}
        """
        return self._client.request("DELETE", f"/social/posts/{encode(id)}")

    def publish_social_post(self, id: PathValue) -> Any:
        """Publish a post now.

        POST /social/posts/{id}/publish
        """
        return self._client.request(
            "POST", f"/social/posts/{encode(id)}/publish"
        )

    def cancel_social_post(self, id: PathValue) -> Any:
        """Cancel a draft, scheduled or failed post.

        POST /social/posts/{id}/cancel
        """
        return self._client.request(
            "POST", f"/social/posts/{encode(id)}/cancel"
        )

    def get_social_post_metrics(self, id: PathValue) -> Any:
        """What the networks report for a published post.

        GET /social/posts/{id}/metrics
        """
        return self._client.request(
            "GET", f"/social/posts/{encode(id)}/metrics"
        )

    def get_social_analytics(self, query: Optional[Query] = None) -> Any:
        """Followers and reach per account, and the posts that did best.

        GET /social/analytics
        Query: from, to, account_id
        """
        return self._client.request("GET", "/social/analytics", query=query)

    def create_connect_handover(self, body: Body) -> Any:
        """A link the person opens to connect a social account, an ad account
        or an app.

        POST /connect/handover
        """
        return self._client.request("POST", "/connect/handover", body=body)

    def list_connect_links(self, query: Optional[Query] = None) -> Any:
        """The newest connect links of the workspace.

        GET /connect/links
        Query: limit, offset
        """
        return self._client.request("GET", "/connect/links", query=query)

    def create_connect_link(self, body: Body) -> Any:
        """Make a single-use link where one of your users connects a social
        account.

        POST /connect/links
        """
        return self._client.request("POST", "/connect/links", body=body)

    def get_connect_link(self, id: PathValue) -> Any:
        """One connect link: its state, and the connected account once it
        completed.

        GET /connect/links/{id}
        """
        return self._client.request("GET", f"/connect/links/{encode(id)}")

    def revoke_connect_link(self, id: PathValue) -> Any:
        """Revoke a connect link that has not finished.

        DELETE /connect/links/{id}
        """
        return self._client.request("DELETE", f"/connect/links/{encode(id)}")
