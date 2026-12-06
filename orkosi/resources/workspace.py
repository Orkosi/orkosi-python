# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The actions of the Orkosi assistant, for an assistant you bring."""

from typing import Any, Optional

from .._base import Body, PathValue, Resource, encode


class WorkspaceResource(Resource):
    """The actions of the Orkosi assistant, for an assistant you bring."""

    def list_actions(self) -> Any:
        """The actions of the Orkosi assistant this key can run.

        GET /actions
        """
        return self._client.request("GET", "/actions")

    def run_action(self, name: PathValue, body: Optional[Body] = None) -> Any:
        """Run one action of the Orkosi assistant for the workspace.

        POST /actions/{name}
        """
        return self._client.request(
            "POST", f"/actions/{encode(name)}", body=body
        )

    def decide_confirmation(
        self, id: PathValue, body: Optional[Body] = None
    ) -> Any:
        """Send the answer of the person to a proposed change.

        POST /confirmations/{id}
        """
        return self._client.request(
            "POST", f"/confirmations/{encode(id)}", body=body
        )
