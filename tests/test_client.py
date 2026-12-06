"""The contract of the library, checked offline with a transport that records.

What is sent (the key, the library name, the route, the query, the body) and
what comes back (the answer, the errors).
"""

import json
import os
import unittest
from urllib.parse import parse_qs, urlsplit

from orkosi import Orkosi, OrkosiConnectionError
from support import API, ClientTest, FakeTransport


class SendingTest(ClientTest):
    def test_a_call_carries_the_key_the_library_name_and_the_route(self):
        transport = FakeTransport({"body": {"data": {"plan": "free"}}})
        answer = self.client(transport).account.me()
        self.assertEqual(answer, {"data": {"plan": "free"}})
        call = transport.calls[0]
        self.assertEqual(call["url"], f"{API}/me")
        self.assertEqual(call["method"], "GET")
        self.assertEqual(call["headers"]["Authorization"], "Bearer ak_test")
        self.assertEqual(call["headers"]["Accept"], "application/json")
        self.assertRegex(
            call["headers"]["User-Agent"], r"^orkosi-python/\d+\.\d+\.\d+$"
        )
        self.assertIsNone(call["body"])
        self.assertNotIn("Content-Type", call["headers"])

    def test_path_values_are_encoded_in_the_order_of_the_route(self):
        transport = FakeTransport({})
        client = self.client(transport)
        client.products.get_product("a/b c?d")
        client.products.get_product(42)
        client.companies.remove_company_member(7, "u 1")
        client.ads.update_ad_set(id="c1", set_id="s/2", body={"name": "x"})
        urls = [call["url"] for call in transport.calls]
        self.assertEqual(
            urls,
            [
                f"{API}/products/a%2Fb%20c%3Fd",
                f"{API}/products/42",
                f"{API}/companies/7/members/u%201",
                f"{API}/ads/campaigns/c1/adsets/s%2F2",
            ],
        )
        self.assertEqual(transport.calls[2]["method"], "DELETE")

    def test_the_body_is_sent_as_json(self):
        transport = FakeTransport({})
        client = self.client(transport)
        client.products.update_product(9, {"name": "Café", "tags": ["a"]})
        call = transport.calls[0]
        self.assertEqual(call["method"], "PATCH")
        self.assertEqual(call["headers"]["Content-Type"], "application/json")
        self.assertIsInstance(call["body"], bytes)
        self.assertEqual(
            json.loads(call["body"].decode("utf-8")),
            {"name": "Café", "tags": ["a"]},
        )
        # A route whose body is optional sends none when none is given.
        client.protocols.run_protocol(3)
        self.assertIsNone(transport.calls[1]["body"])
        self.assertNotIn("Content-Type", transport.calls[1]["headers"])

    def test_the_query_follows_the_three_rules(self):
        transport = FakeTransport({})
        self.client(transport).products.list_products(
            {
                "limit": 5,
                "status": None,
                "archived": False,
                "fresh": True,
                "tag": ["a", "b"],
                "filters": [{"dim": "page"}],
                "range": {"from": "2026-01-01"},
                "from": "2026-01-01 10:00",
            }
        )
        url = urlsplit(transport.calls[0]["url"])
        self.assertEqual(url.path, "/api/v1/public/products")
        query = parse_qs(url.query, keep_blank_values=True)
        self.assertEqual(query["limit"], ["5"])
        # An empty value is left out.
        self.assertNotIn("status", query)
        # A boolean is true or false.
        self.assertEqual(query["archived"], ["false"])
        self.assertEqual(query["fresh"], ["true"])
        # A list of scalars repeats the key.
        self.assertEqual(query["tag"], ["a", "b"])
        self.assertIn("tag=a&tag=b", url.query)
        # Anything else is one JSON string.
        self.assertEqual(query["filters"], ['[{"dim":"page"}]'])
        self.assertEqual(query["range"], ['{"from":"2026-01-01"}'])
        self.assertEqual(query["from"], ["2026-01-01 10:00"])

    def test_a_query_of_empty_values_adds_nothing_to_the_route(self):
        transport = FakeTransport({})
        client = self.client(transport)
        client.products.list_products()
        client.products.list_products({"status": None, "tag": []})
        client.products.get_product_analytics(4, {"period": "30d"})
        urls = [call["url"] for call in transport.calls]
        self.assertEqual(urls[0], f"{API}/products")
        self.assertEqual(urls[1], f"{API}/products")
        self.assertEqual(urls[2], f"{API}/products/4/analytics?period=30d")

    def test_a_call_without_a_key_fails_before_it_is_sent(self):
        transport = FakeTransport({})
        client = self.client(transport, api_key="")
        self.assertIsNone(client.api_key)
        error = self.error_of(client.account.me)
        self.assertEqual(error.code, "NO_API_KEY")
        self.assertEqual(error.status, 0)
        self.assertIn("ORKOSI_API_KEY", error.message)
        self.assertEqual(transport.calls, [])

    def test_the_open_routes_need_no_key_and_never_send_one(self):
        created = {"status": 201, "body": {"data": {"api_key": "ak_new"}}}
        transport = FakeTransport(created)
        answer = self.client(transport, api_key=None).account.signup(
            {"email": "ada@example.com"}
        )
        self.assertEqual(answer, {"data": {"api_key": "ak_new"}})
        self.assertEqual(transport.calls[0]["url"], f"{API}/signup")
        self.assertEqual(transport.calls[0]["method"], "POST")

        client = self.client(transport)
        client.meta.health()
        client.meta.openapi()
        client.tools.list_free_tools({"lang": "en"})
        self.assertEqual(len(transport.calls), 4)
        for call in transport.calls:
            self.assertNotIn("Authorization", call["headers"], call["url"])

    def test_the_key_and_the_server_default_to_the_environment(self):
        os.environ["ORKOSI_API_KEY"] = "ak_env"
        os.environ["ORKOSI_API_URL"] = "http://localhost:3000"
        transport = FakeTransport({})
        Orkosi(transport=transport).account.me()
        Orkosi("ak_given", transport=transport).account.me()
        first, second = transport.calls
        self.assertEqual(
            first["url"], "http://localhost:3000/api/v1/public/me"
        )
        self.assertEqual(first["headers"]["Authorization"], "Bearer ak_env")
        self.assertEqual(second["headers"]["Authorization"], "Bearer ak_given")

    def test_the_server_address_with_and_without_the_prefix(self):
        transport = FakeTransport({})
        local = "http://localhost:3000"
        self.client(transport, base_url=f"{local}/").meta.health()
        self.client(transport, base_url=f"{local}/api/v1/public").account.me()
        self.client(transport, base_url=f"{local}/api/v1/public/").account.me()
        urls = [call["url"] for call in transport.calls]
        self.assertEqual(urls[0], f"{local}/api/v1/public/health")
        self.assertEqual(urls[1], f"{local}/api/v1/public/me")
        self.assertEqual(urls[2], f"{local}/api/v1/public/me")
        self.assertEqual(self.client(transport).base_url, API)
        with self.assertRaises(ValueError):
            self.client(transport, base_url="localhost:3000")

    def test_the_generic_call_reaches_any_route(self):
        transport = FakeTransport({"body": {"data": [1]}})
        client = self.client(transport)
        answer = client.request("get", "/products", {"limit": 1})
        self.assertEqual(answer, {"data": [1]})
        client.request("POST", "/new/route", None, {"a": 1})
        client.request("POST", "/signup", body={"email": "a@b.c"}, auth=False)
        first, second, third = transport.calls
        self.assertEqual(first["method"], "GET")
        self.assertEqual(first["url"], f"{API}/products?limit=1")
        self.assertEqual(second["url"], f"{API}/new/route")
        self.assertEqual(json.loads(second["body"]), {"a": 1})
        self.assertNotIn("Authorization", third["headers"])


class AnswerTest(ClientTest):
    def test_an_empty_answer_is_none(self):
        transport = FakeTransport({"status": 204}, {"status": 200, "body": ""})
        client = self.client(transport)
        self.assertIsNone(client.products.archive_product(1))
        self.assertIsNone(client.meta.health())

    def test_an_error_answer_carries_every_field(self):
        body = {"error": "Product not found", "code": "NOT_FOUND"}
        transport = FakeTransport(
            {"status": 404, "body": body, "headers": {"X-Request-Id": "req_1"}}
        )
        error = self.error_of(self.client(transport).products.get_product, 9)
        self.assertEqual(error.status, 404)
        self.assertEqual(error.code, "NOT_FOUND")
        self.assertEqual(error.request_id, "req_1")
        self.assertEqual(error.body, body)
        self.assertEqual(
            error.message, "GET /products/9: 404 Product not found"
        )
        self.assertEqual(str(error), error.message)
        self.assertNotIsInstance(error, OrkosiConnectionError)

    def test_a_nested_error_and_a_text_answer_are_read_too(self):
        nested = {
            "error": {"message": "Bad input", "code": "VALIDATION_ERROR"}
        }
        transport = FakeTransport(
            {"status": 422, "body": nested},
            {"status": 502, "body": "<html>bad gateway</html>"},
            {"status": 500, "body": "[1, 2]"},
        )
        client = self.client(transport)
        error = self.error_of(client.tasks.create_task, {"title": "x"})
        self.assertEqual(error.code, "VALIDATION_ERROR")
        self.assertEqual(error.message, "POST /tasks: 422 Bad input")
        self.assertEqual(error.body, nested)
        self.assertIsNone(error.request_id)

        error = self.error_of(client.tasks.create_task, {"title": "x"})
        self.assertEqual(error.status, 502)
        self.assertIsNone(error.code)
        self.assertEqual(error.body, "<html>bad gateway</html>")
        self.assertEqual(error.message, "POST /tasks: 502 Bad Gateway")

        error = self.error_of(client.tasks.create_task, {"title": "x"})
        self.assertEqual(error.status, 500)
        self.assertEqual(error.body, [1, 2])


if __name__ == "__main__":
    unittest.main()
