"""Endpoint tests that start the actual Next.js server.

These tests are deliberately self-contained: `make verify` builds the app first,
then this module starts a development server and a production server on free
ports. No worker, LiveKit project, or provider key is needed.

The token checks are contract checks, not a security proof. The loopback
Host/Origin checks are development safeguards; see SECURITY.md.
"""
import base64
import http.client
import json
import os
import shutil
import signal
import socket
import subprocess
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
NPM = shutil.which("npm")

PLACEHOLDER = {
    "LIVEKIT_URL": "wss://example.invalid",
    "LIVEKIT_API_KEY": "demo-key",
    "LIVEKIT_API_SECRET": "demo-secret",
    "AGENT_NAME": "ai-sdr",
}
SECRET_KEYS = (
    "LIVEKIT_URL",
    "LIVEKIT_API_KEY",
    "LIVEKIT_API_SECRET",
    "DEEPGRAM_API_KEY",
    "CARTESIA_API_KEY",
)


def free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def jwt_payload(token):
    payload = token.split(".")[1]
    payload += "=" * (-len(payload) % 4)
    return json.loads(base64.urlsafe_b64decode(payload.encode("ascii")))


class NextServer:
    def __init__(self, mode, extra_env):
        if NPM is None:
            raise unittest.SkipTest("npm is not installed")
        self.port = free_port()
        self.log_path = Path(os.environ.get("TMPDIR", "/tmp")) / (
            "sdr-%s-%s.log" % (mode, self.port)
        )
        self.log = open(self.log_path, "w")
        env = {k: v for k, v in os.environ.items() if k not in SECRET_KEYS}
        env.update(extra_env)
        env["CI"] = "1"
        env["NEXT_TELEMETRY_DISABLED"] = "1"
        env["NODE_ENV"] = "development" if mode == "dev" else "production"
        command = [
            NPM,
            "run",
            "dev" if mode == "dev" else "start",
            "--",
            "-p",
            str(self.port),
        ]
        self.process = subprocess.Popen(
            command,
            cwd=str(WEB),
            env=env,
            stdout=self.log,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
        self._wait_until_ready()

    def _wait_until_ready(self):
        deadline = time.time() + 90
        while time.time() < deadline:
            if self.process.poll() is not None:
                self.log.flush()
                tail = self.log_path.read_text(errors="replace")[-2000:]
                raise RuntimeError(
                    "server exited with %s:\n%s" % (self.process.returncode, tail)
                )
            connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=1)
            try:
                connection.request("GET", "/")
                response = connection.getresponse()
                response.read()
                return
            except OSError:
                time.sleep(0.5)
            finally:
                connection.close()
        raise RuntimeError("server did not become ready; see %s" % self.log_path)

    def request(self, path="/api/connect", host=None, origin=None, method="POST"):
        host = host or "127.0.0.1:%s" % self.port
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=10)
        connection.putrequest(method, path, skip_host=True)
        connection.putheader("Host", host)
        if origin is not None:
            connection.putheader("Origin", origin)
        connection.putheader("Content-Length", "0")
        connection.endheaders()
        response = connection.getresponse()
        body = response.read().decode("utf-8", errors="replace")
        headers = {k.lower(): v for k, v in response.getheaders()}
        status = response.status
        connection.close()
        return status, headers, body

    def stop(self):
        if self.process.poll() is None:
            try:
                os.killpg(os.getpgid(self.process.pid), signal.SIGTERM)
            except ProcessLookupError:
                pass
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(os.getpgid(self.process.pid), signal.SIGKILL)
                except ProcessLookupError:
                    pass
        self.log.close()


class DevEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = NextServer("dev", PLACEHOLDER)

    @classmethod
    def tearDownClass(cls):
        cls.server.stop()

    def test_loopback_origin_returns_token(self):
        status, headers, body = self.server.request(
            origin="http://127.0.0.1:%s" % self.server.port
        )
        self.assertEqual(status, 200, body)
        self.assertEqual(headers.get("cache-control"), "no-store")
        self.assertNotIn("demo-secret", body)
        payload = json.loads(body)
        self.assertEqual(payload["serverUrl"], "wss://example.invalid")
        self.assertIn("token", payload)

    def test_token_claims(self):
        status, _, body = self.server.request(
            origin="http://127.0.0.1:%s" % self.server.port
        )
        self.assertEqual(status, 200, body)
        claims = jwt_payload(json.loads(body)["token"])
        video = claims["video"]
        self.assertTrue(video["room"].startswith("sdr-test-"))
        self.assertTrue(video["roomJoin"])
        self.assertTrue(video["canPublish"])
        self.assertTrue(video["canSubscribe"])
        self.assertTrue(video["canPublishData"])
        room_config = claims["roomConfig"]
        self.assertEqual(room_config["maxParticipants"], 2)
        self.assertEqual(room_config["agents"][0]["agentName"], "ai-sdr")
        self.assertEqual(claims["exp"] - claims["nbf"], 600)
        self.assertTrue(claims["sub"].startswith("tester-"))
        self.assertEqual(claims["iss"], "demo-key")

    def test_localhost_origin_allowed(self):
        status, _, body = self.server.request(
            host="localhost:%s" % self.server.port,
            origin="http://localhost:%s" % self.server.port,
        )
        self.assertEqual(status, 200, body)

    def test_external_origin_denied(self):
        status, _, body = self.server.request(origin="https://example.com")
        self.assertEqual(status, 403, body)

    def test_external_host_denied(self):
        status, _, body = self.server.request(
            host="example.com:%s" % self.server.port,
            origin="http://example.com:%s" % self.server.port,
        )
        self.assertEqual(status, 403, body)

    def test_mismatched_local_origin_denied(self):
        status, _, body = self.server.request(
            host="127.0.0.1:%s" % self.server.port,
            origin="http://localhost:%s" % self.server.port,
        )
        self.assertEqual(status, 403, body)

    def test_missing_origin_allowed_for_non_browser_clients(self):
        # Documented limitation: a non-browser client can omit Origin. It still
        # needs a loopback-looking Host, which it can also forge.
        status, _, body = self.server.request(origin=None)
        self.assertEqual(status, 200, body)

    def test_get_method_not_allowed(self):
        status, _, body = self.server.request(method="GET")
        self.assertIn(status, (404, 405), body)


class ProductionEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (WEB / ".next").exists():
            raise unittest.SkipTest("run npm run build first")
        cls.server = NextServer(
            "start",
            dict(PLACEHOLDER, NODE_ENV="production"),
        )

    @classmethod
    def tearDownClass(cls):
        cls.server.stop()

    def test_production_mode_rejected(self):
        status, _, body = self.server.request(
            origin="http://127.0.0.1:%s" % self.server.port
        )
        self.assertEqual(status, 403, body)
        self.assertIn("locally only", body)


class MissingEnvTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if (WEB / ".env.local").exists():
            raise unittest.SkipTest("web/.env.local would be loaded by Next.js")
        cls.server = NextServer("dev", {"LIVEKIT_URL": "wss://example.invalid"})

    @classmethod
    def tearDownClass(cls):
        cls.server.stop()

    def test_missing_secrets_returns_503(self):
        status, _, body = self.server.request(
            origin="http://127.0.0.1:%s" % self.server.port
        )
        self.assertEqual(status, 503, body)
        self.assertIn("missing", body)


if __name__ == "__main__":
    unittest.main()
