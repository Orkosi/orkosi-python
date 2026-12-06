# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The appointment book of a product: services, team, free times, appointments
and clients.
"""

from typing import Any, Optional

from .._base import Body, PathValue, Query, Resource, encode


class BookingsResource(Resource):
    """The appointment book of a product: services, team, free times,
    appointments and clients.
    """

    def list_booking_services(self, query: Optional[Query] = None) -> Any:
        """The services that can be booked.

        GET /bookings/services
        Query: product_id
        """
        return self._client.request("GET", "/bookings/services", query=query)

    def list_booking_staff(self, query: Optional[Query] = None) -> Any:
        """The team members that can be given an appointment.

        GET /bookings/staff
        Query: product_id
        """
        return self._client.request("GET", "/bookings/staff", query=query)

    def get_booking_availability(self, query: Optional[Query] = None) -> Any:
        """The free times of a service, day by day.

        GET /bookings/availability
        Query: product_id, service_id, staff_id, from, days
        """
        return self._client.request(
            "GET", "/bookings/availability", query=query
        )

    def list_booking_appointments(self, query: Optional[Query] = None) -> Any:
        """The appointments, by start time.

        GET /bookings/appointments
        Query: product_id, from, to, status, staff_id, include_cancelled,
            limit, offset
        """
        return self._client.request(
            "GET", "/bookings/appointments", query=query
        )

    def create_booking_appointment(
        self, body: Body, query: Optional[Query] = None
    ) -> Any:
        """Book a client into a free time.

        POST /bookings/appointments
        Query: product_id
        """
        return self._client.request(
            "POST", "/bookings/appointments", body=body, query=query
        )

    def get_booking_appointment(
        self, id: PathValue, query: Optional[Query] = None
    ) -> Any:
        """One appointment, by its id or its reference code.

        GET /bookings/appointments/{id}
        Query: product_id
        """
        return self._client.request(
            "GET", f"/bookings/appointments/{encode(id)}", query=query
        )

    def update_booking_appointment(
        self, id: PathValue, body: Body, query: Optional[Query] = None
    ) -> Any:
        """Move an appointment, hand it to someone else, mark it or edit its
        note.

        PATCH /bookings/appointments/{id}
        Query: product_id
        """
        return self._client.request(
            "PATCH",
            f"/bookings/appointments/{encode(id)}",
            body=body,
            query=query,
        )

    def cancel_booking_appointment(
        self, id: PathValue, body: Body, query: Optional[Query] = None
    ) -> Any:
        """Cancel an appointment.

        POST /bookings/appointments/{id}/cancel
        Query: product_id
        """
        return self._client.request(
            "POST",
            f"/bookings/appointments/{encode(id)}/cancel",
            body=body,
            query=query,
        )

    def list_booking_clients(self, query: Optional[Query] = None) -> Any:
        """The clients of the business, by name.

        GET /bookings/clients
        Query: product_id, q, limit, offset
        """
        return self._client.request("GET", "/bookings/clients", query=query)
