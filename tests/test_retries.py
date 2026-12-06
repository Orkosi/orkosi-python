"""What is repeated and what is not: rate limit, gateway, network."""

import socket
import unittest

from orkosi import OrkosiConnectionError, OrkosiError
from support import ClientTest, FakeTransport

LIMITED = {
    "status": 429,
    "body": {"error": "Slow down", "code": "RATE_LIMITED"},
    "headers": {"Retry-After": "0"},
}
DOWN = {
    "status": 503,
    "body": "upstream down",
    "headers": {"retry-after": "0"},
}


class RetryTest(ClientTest):
    def test_a_rate_limit_is_repeated_for_a_write(self):
        created = {"status": 201, "body": {"data": {"id": 1}}}
        transport = FakeTransport(LIMITED, created)
        answer = self.client(transport).tasks.create_task({"title": "x"})
        self.assertEqual(answer, {"data": {"id": 1}})
        self.assertEqual(len(transport.calls), 2)
        self.assertEqual(
            transport.calls[0]["body"], transport.calls[1]["body"]
        )
        # Retry-After: 0 means now.
        self.assertEqual(self.waits, [])

    def test_a_rate_limit_is_repeated_up_to_max_retries(self):
        transport = FakeTransport(LIMITED)
        client = self.client(transport, max_retries=1)
        error = self.error_of(client.tasks.create_task, {"title": "x"})
        self.assertEqual(error.status, 429)
        self.assertEqual(error.code, "RATE_LIMITED")
        self.assertEqual(len(transport.calls), 2)

        transport = FakeTransport(LIMITED)
        self.error_of(self.client(transport).account.me)
        self.assertEqual(len(transport.calls), 3)

        transport = FakeTransport(LIMITED)
        self.error_of(self.client(transport, max_retries=0).account.me)
        self.assertEqual(len(transport.calls), 1)

    def test_an_unreachable_gateway_is_repeated_for_a_read(self):
        for status in (502, 503, 504):
            down = dict(DOWN, status=status)
            transport = FakeTransport(down, {"body": {"data": []}})
            answer = self.client(transport).products.list_products()
            self.assertEqual(answer, {"data": []})
            self.assertEqual(len(transport.calls), 2, status)

    def test_an_unreachable_gateway_is_never_repeated_for_a_write(self):
        calls = (
            lambda c: c.products.create_product({"name": "x"}),
            lambda c: c.products.update_product(1, {"name": "x"}),
            lambda c: c.radar.save_brand_radar_monitor({"product_id": 1}),
            lambda c: c.products.archive_product(1),
        )
        for call in calls:
            transport = FakeTransport(DOWN)
            error = self.error_of(call, self.client(transport))
            self.assertEqual(error.status, 503)
            self.assertEqual(error.body, "upstream down")
            self.assertEqual(len(transport.calls), 1)

    def test_a_network_failure_on_a_write_is_raised_once(self):
        failure = OSError("connection reset")
        transport = FakeTransport(failure)
        error = self.error_of(
            self.client(transport).tasks.create_task,
            {"title": "x"},
            kind=OrkosiConnectionError,
        )
        self.assertIsInstance(error, OrkosiError)
        self.assertEqual(error.status, 0)
        self.assertEqual(error.code, "CONNECTION_ERROR")
        self.assertEqual(error.message, "POST /tasks: connection reset")
        self.assertIs(error.__cause__, failure)
        self.assertEqual(len(transport.calls), 1)

    def test_a_network_failure_on_a_read_is_repeated_then_raised(self):
        transport = FakeTransport(OSError("down"), {"body": {"data": 1}})
        self.assertEqual(self.client(transport).account.me(), {"data": 1})
        self.assertEqual(len(transport.calls), 2)

        transport = FakeTransport(socket.timeout("timed out"))
        client = self.client(transport, timeout=1.5)
        error = self.error_of(client.account.me, kind=OrkosiConnectionError)
        self.assertEqual(error.message, "GET /me: no answer within 1.5 s")
        self.assertEqual(len(transport.calls), 3)

    def test_the_wait_is_retry_after_else_half_a_second_doubling(self):
        def waits_for(headers, **options):
            self.waits.clear()
            limited = {"status": 429, "body": {}, "headers": headers}
            client = self.client(FakeTransport(limited), **options)
            self.error_of(client.account.me)
            return list(self.waits)

        self.assertEqual(waits_for({"Retry-After": "7"}), [7.0, 7.0])
        self.assertEqual(waits_for({"retry-after": "1.5"}), [1.5, 1.5])
        self.assertEqual(waits_for({}), [0.5, 1.0])
        self.assertEqual(
            waits_for({}, max_retries=8),
            [0.5, 1.0, 2.0, 4.0, 8.0, 16.0, 30.0, 30.0],
        )
        # Never more than 30 seconds, whatever the server asks.
        self.assertEqual(waits_for({"Retry-After": "600"}), [30.0, 30.0])
        # A date is not a number of seconds: the library falls back.
        date = "Wed, 21 Oct 2026 07:28:00 GMT"
        self.assertEqual(waits_for({"Retry-After": date}), [0.5, 1.0])

        self.waits.clear()
        transport = FakeTransport(OSError("down"))
        self.error_of(self.client(transport).account.me)
        self.assertEqual(self.waits, [0.5, 1.0])


if __name__ == "__main__":
    unittest.main()
