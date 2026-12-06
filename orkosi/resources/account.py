# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Sign up and identity."""

from typing import Any

from .._base import Body, Resource


class AccountResource(Resource):
    """Sign up and identity."""

    def signup(self, body: Body) -> Any:
        """Create an account and get an API key.

        POST /signup
        """
        return self._client.request("POST", "/signup", body=body, auth=False)

    def me(self) -> Any:
        """Who am I: workspace, plan, scopes and credit balance.

        GET /me
        """
        return self._client.request("GET", "/me")
