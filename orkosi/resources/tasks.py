# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""Work orders on a product; Orkosi builds them."""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class TasksResource(Resource):
    """Work orders on a product; Orkosi builds them."""

    def list_tasks(self, query: Optional[Query] = None) -> Any:
        """List tasks.

        GET /tasks
        Query: limit, offset, status, priority, product_id, assignee
        """
        return self._client.request("GET", "/tasks", query=query)

    def create_task(self, body: Body) -> Any:
        """Create a task on a product.

        POST /tasks
        """
        return self._client.request("POST", "/tasks", body=body)

    def get_task(self, id: PathValue) -> Any:
        """Get a task.

        GET /tasks/{id}
        """
        return self._client.request("GET", f"/tasks/{encode(id)}")

    def update_task(self, id: PathValue, body: Body) -> Any:
        """Update a task.

        PATCH /tasks/{id}
        """
        return self._client.request("PATCH", f"/tasks/{encode(id)}", body=body)

    def cancel_task(self, id: PathValue) -> Any:
        """Cancel a task (status cancelled).

        DELETE /tasks/{id}
        """
        return self._client.request("DELETE", f"/tasks/{encode(id)}")

    def decide_task(self, id: PathValue, body: Body) -> Any:
        """Approve, reject or answer a task that waits for the person.

        POST /tasks/{id}/decide
        """
        return self._client.request(
            "POST", f"/tasks/{encode(id)}/decide", body=body
        )

    def get_task_report(self, id: PathValue) -> Any:
        """The task report as Markdown.

        GET /tasks/{id}/report
        """
        return self._client.request("GET", f"/tasks/{encode(id)}/report")
