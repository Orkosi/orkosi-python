"""The default transport (urllib), checked against a server on this machine.

Nothing leaves the loopback address: the tests still run offline.
"""

import json
import os
import socket
import ssl
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest import mock

from orkosi import Orkosi, OrkosiConnectionError, OrkosiError
from orkosi import transport as transport_module

PREFIX = "/api/v1/public"


class Handler(BaseHTTPRequestHandler):
    """Records each request and answers from the queue of its server."""

    protocol_version = "HTTP/1.1"

    def answer(self):
        length = int(self.headers.get("Content-Length") or 0)
        self.server.seen.append(
            {
                "method": self.command,
                "path": self.path,
                "headers": {k.lower(): v for k, v in self.headers.items()},
                "body": self.rfile.read(length) if length else b"",
            }
        )
        answers = self.server.answers
        status, headers, text = (
            answers.pop(0) if len(answers) > 1 else answers[0]
        )
        if status == 0:
            # Say nothing until the test is over: the client must give up.
            self.server.release.wait(10)
            self.close_connection = True
            return
        raw = text.encode("utf-8")
        self.send_response(status)
        for name, value in headers.items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    do_GET = do_POST = do_PATCH = do_PUT = do_DELETE = answer

    def log_message(self, format, *args):
        pass


class TransportTest(unittest.TestCase):
    def setUp(self):
        # No proxy and no key from the machine: the call goes where it says.
        patcher = mock.patch.dict(os.environ, {"no_proxy": "*"})
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("ORKOSI_API_KEY", None)
        os.environ.pop("ORKOSI_API_URL", None)

    def serve(self, *answers):
        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        server.daemon_threads = True
        server.answers = list(answers)
        server.seen = []
        server.release = threading.Event()
        server.origin = f"http://127.0.0.1:{server.server_address[1]}"
        thread = threading.Thread(
            target=server.serve_forever, args=(0.02,), daemon=True
        )
        thread.start()

        def stop():
            server.release.set()
            server.shutdown()
            server.server_close()
            thread.join(5)

        self.addCleanup(stop)
        return server

    def client(self, server, **options):
        options.setdefault("sleep", lambda seconds: None)
        return Orkosi("ak_test", base_url=server.origin, **options)

    def test_a_read_reaches_the_server_with_its_headers(self):
        server = self.serve((200, {}, '{"data": {"plan": "free"}}'))
        answer = self.client(server).products.list_products({"limit": 2})
        self.assertEqual(answer, {"data": {"plan": "free"}})
        seen = server.seen[0]
        self.assertEqual(seen["method"], "GET")
        self.assertEqual(seen["path"], f"{PREFIX}/products?limit=2")
        self.assertEqual(seen["headers"]["authorization"], "Bearer ak_test")
        self.assertEqual(seen["headers"]["accept"], "application/json")
        self.assertRegex(seen["headers"]["user-agent"], r"^orkosi-python/\d")
        self.assertEqual(seen["body"], b"")

    def test_a_write_sends_its_json_body(self):
        server = self.serve((201, {}, '{"data": {"id": 1}}'))
        client = self.client(server)
        answer = client.tasks.create_task({"title": "Preço"})
        self.assertEqual(answer, {"data": {"id": 1}})
        client.products.update_product("a b", {"name": "x"})
        client.products.archive_product(3)
        client.social.publish_social_post(4)
        post, patch, delete, bare = server.seen
        self.assertEqual(post["method"], "POST")
        self.assertEqual(post["headers"]["content-type"], "application/json")
        self.assertEqual(json.loads(post["body"]), {"title": "Preço"})
        self.assertEqual(patch["method"], "PATCH")
        self.assertEqual(patch["path"], f"{PREFIX}/products/a%20b")
        self.assertEqual(delete["method"], "DELETE")
        self.assertEqual(bare["method"], "POST")
        self.assertEqual(bare["body"], b"")
        self.assertNotIn("content-type", bare["headers"])

    def test_an_error_status_is_an_answer_not_a_failure(self):
        body = '{"error": "Invalid API key", "code": "UNAUTHORIZED"}'
        server = self.serve(
            (401, {"X-Request-Id": "req_9"}, body), (204, {}, "")
        )
        client = self.client(server)
        with self.assertRaises(OrkosiError) as raised:
            client.account.me()
        error = raised.exception
        self.assertNotIsInstance(error, OrkosiConnectionError)
        self.assertEqual(error.status, 401)
        self.assertEqual(error.code, "UNAUTHORIZED")
        self.assertEqual(error.request_id, "req_9")
        self.assertEqual(error.message, "GET /me: 401 Invalid API key")
        self.assertIsNone(client.products.archive_product(1))

    def test_a_gateway_error_is_repeated_for_a_read(self):
        server = self.serve(
            (503, {"Retry-After": "0"}, "upstream down"),
            (429, {"Retry-After": "0"}, "{}"),
            (200, {}, '{"data": []}'),
        )
        self.assertEqual(self.client(server).account.me(), {"data": []})
        self.assertEqual(len(server.seen), 3)

    def test_a_closed_port_is_a_connection_error(self):
        with socket.socket() as free:
            free.bind(("127.0.0.1", 0))
            port = free.getsockname()[1]
        client = Orkosi(
            "ak_test",
            base_url=f"http://127.0.0.1:{port}",
            sleep=lambda seconds: None,
            max_retries=1,
        )
        with self.assertRaises(OrkosiConnectionError) as raised:
            client.account.me()
        self.assertEqual(raised.exception.status, 0)
        self.assertIsInstance(raised.exception.__cause__, OSError)

    def test_a_silent_server_is_a_connection_error_after_the_timeout(self):
        server = self.serve((0, {}, ""))
        client = self.client(server, timeout=0.2)
        with self.assertRaises(OrkosiConnectionError) as raised:
            client.tasks.create_task({"title": "x"})
        self.assertEqual(
            raised.exception.message, "POST /tasks: no answer within 0.2 s"
        )
        self.assertEqual(len(server.seen), 1)

    def test_a_redirect_to_another_host_does_not_carry_the_key(self):
        other = self.serve((200, {}, '{"data": "moved"}'))
        elsewhere = {"Location": f"{other.origin}{PREFIX}/me"}
        server = self.serve((302, elsewhere, ""))
        self.assertEqual(self.client(server).account.me(), {"data": "moved"})
        self.assertIn("authorization", server.seen[0]["headers"])
        self.assertNotIn("authorization", other.seen[0]["headers"])
        self.assertIn("user-agent", other.seen[0]["headers"])

    def test_a_redirect_on_the_same_host_keeps_the_key(self):
        server = self.serve(
            (302, {"Location": f"{PREFIX}/account"}, ""),
            (200, {}, '{"data": "here"}'),
        )
        self.assertEqual(self.client(server).account.me(), {"data": "here"})
        self.assertEqual(server.seen[1]["path"], f"{PREFIX}/account")
        self.assertEqual(
            server.seen[1]["headers"]["authorization"], "Bearer ak_test"
        )


class CertificatesTest(unittest.TestCase):
    def test_the_macos_roots_are_a_last_resort_and_still_verify(self):
        context = transport_module.https_context()
        if context is not None:
            # Only where Python has no roots of its own, and never unverified.
            self.assertEqual(sys.platform, "darwin")
            self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
            self.assertTrue(context.check_hostname)
            self.assertGreater(context.cert_store_stats()["x509_ca"], 0)

    def test_python_with_roots_of_its_own_is_left_alone(self):
        with mock.patch.object(transport_module.sys, "platform", "linux"):
            self.assertIsNone(transport_module.https_context())
        roots = ssl.get_default_verify_paths()._replace(cafile=__file__)
        with mock.patch.object(
            transport_module.ssl, "get_default_verify_paths", lambda: roots
        ):
            self.assertIsNone(transport_module.https_context())

    def test_python_without_roots_on_macos_gets_the_roots_of_macos(self):
        if not os.path.isfile(transport_module.MACOS_ROOTS):
            self.skipTest("not macOS: the file of its roots is not here")
        none = ssl.get_default_verify_paths()._replace(
            cafile=None, capath=None
        )
        empty = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        with (
            mock.patch.object(transport_module.sys, "platform", "darwin"),
            mock.patch.object(
                transport_module.ssl, "get_default_verify_paths", lambda: none
            ),
            mock.patch.object(
                transport_module.ssl, "create_default_context", lambda: empty
            ),
        ):
            context = transport_module.https_context()
        self.assertIs(context, empty)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)
        self.assertGreater(context.cert_store_stats()["x509_ca"], 0)


if __name__ == "__main__":
    unittest.main()
