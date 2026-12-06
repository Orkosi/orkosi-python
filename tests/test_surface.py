"""The generated half: every area on the client, every method a real call."""

import inspect
import json
import re
import unittest
from pathlib import Path

import orkosi
from orkosi._base import Resource
from support import API, ClientTest, FakeTransport


class SurfaceTest(ClientTest):
    def areas(self, client):
        return {
            name: area
            for name, area in vars(client).items()
            if isinstance(area, Resource)
        }

    def test_every_area_of_the_api_is_on_the_client(self):
        client = self.client(FakeTransport({}))
        areas = self.areas(client)
        for name in (
            "account",
            "products",
            "tasks",
            "social",
            "ads",
            "billing",
            "tools",
            "bookings",
            "radar",
            "meta",
        ):
            self.assertIn(name, areas)
        self.assertTrue(callable(client.social.create_social_post))
        self.assertEqual(
            list(inspect.signature(client.ads.update_ad_set).parameters),
            ["id", "set_id", "body"],
        )
        self.assertEqual(
            list(
                inspect.signature(
                    client.bookings.update_booking_appointment
                ).parameters
            ),
            ["id", "body", "query"],
        )

    def test_every_generated_method_sends_a_well_formed_request(self):
        transport = FakeTransport({})
        client = self.client(transport)
        count = 0
        for area_name, area in self.areas(client).items():
            methods = inspect.getmembers(area, inspect.ismethod)
            for name, method in methods:
                if name.startswith("_"):
                    continue
                arguments = []
                for parameter in inspect.signature(method).parameters.values():
                    if parameter.name == "body":
                        arguments.append({"a": 1})
                    elif parameter.name == "query":
                        arguments.append({"q": "x y"})
                    else:
                        arguments.append("v 1/2")
                self.assertIsNotNone(method.__doc__, name)
                self.assertEqual(method(*arguments), {"data": {}})
                count += 1
                call = transport.calls[-1]
                where = f"{area_name}.{name}: {call['url']}"
                self.assertTrue(call["url"].startswith(f"{API}/"), where)
                self.assertNotRegex(call["url"], r"[{} ]", where)
                self.assertIn(
                    call["method"],
                    ("GET", "POST", "PATCH", "PUT", "DELETE"),
                    where,
                )
                if "body" in inspect.signature(method).parameters:
                    self.assertEqual(json.loads(call["body"]), {"a": 1}, where)
                if "query" in inspect.signature(method).parameters:
                    self.assertTrue(call["url"].endswith("?q=x+y"), where)
        self.assertGreater(count, 100)
        self.assertEqual(count, len(transport.calls))

    def test_the_version_is_the_one_of_the_manifest(self):
        self.assertRegex(orkosi.VERSION, r"^\d+\.\d+\.\d+$")
        self.assertEqual(orkosi.__version__, orkosi.VERSION)
        self.assertRegex(orkosi.API_VERSION, r"^\d+\.\d+\.\d+$")
        manifest = Path(__file__).resolve().parent.parent / "pyproject.toml"
        declared = re.search(
            r'^version = "([^"]+)"$', manifest.read_text("utf-8"), re.M
        )
        self.assertIsNotNone(declared)
        self.assertEqual(declared.group(1), orkosi.VERSION)


if __name__ == "__main__":
    unittest.main()
