"""What the tests share: a transport that records, and a clean environment."""

import json
import os
import unittest
from unittest import mock

from orkosi import Orkosi, OrkosiError

API = "https://orkosi.com/api/v1/public"


class FakeTransport:
    """Records each request and answers from a queue; the last one repeats."""

    def __init__(self, *answers):
        self.answers = list(answers) or [{}]
        self.calls = []

    def __call__(self, method, url, headers, body, timeout):
        self.calls.append(
            {"method": method, "url": url, "headers": headers, "body": body}
        )
        more = len(self.answers) > 1
        answer = self.answers.pop(0) if more else self.answers[0]
        if isinstance(answer, Exception):
            raise answer
        status = answer.get("status", 200)
        body = answer.get("body", {"data": {}})
        text = body if isinstance(body, str) else json.dumps(body)
        raw = b"" if status == 204 else text.encode("utf-8")
        return status, answer.get("headers", {}), raw


class ClientTest(unittest.TestCase):
    def setUp(self):
        # The tests decide what the environment says, not the machine.
        patcher = mock.patch.dict(os.environ)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("ORKOSI_API_KEY", None)
        os.environ.pop("ORKOSI_API_URL", None)
        self.waits = []

    def client(self, transport, api_key="ak_test", **options):
        options.setdefault("sleep", self.waits.append)
        return Orkosi(api_key, transport=transport, **options)

    def error_of(self, call, *args, kind=OrkosiError):
        with self.assertRaises(kind) as raised:
            call(*args)
        return raised.exception
