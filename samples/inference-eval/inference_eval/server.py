# Copyright (c) 2026 CEDR1C. All rights reserved. Evaluation use only; see LICENSE in the repository root.
"""A tiny HTTP model server (standard library only).

POST /v1/classify  {"text": "..."}  ->  {"category", "urgency", "confidence", "model"}
GET  /health                         ->  {"status": "ok", "model": "..."}
Errors: 400 invalid JSON or missing/non-string text, 413 body over MAX_BODY bytes, 404 unknown path, 500 model failure.
Options simulate real serving conditions: fixed latency, and a deterministic failure every Nth request.
"""
from __future__ import annotations

import argparse
import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

from .models import MODELS

MAX_BODY = 8 * 1024


class _Handler(BaseHTTPRequestHandler):
    server: "ModelServer"

    def log_message(self, *args: Any) -> None:       # keep test and CLI output quiet
        return

    def _send(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload).encode()
        try:
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass                    # the client gave up (for example a timeout): routine, not an error worth a traceback

    def do_GET(self) -> None:
        if self.path == "/health":
            self._send(200, {"status": "ok", "model": self.server.model_name})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/v1/classify":
            self._send(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length") or 0)
        if length > MAX_BODY:
            self._send(413, {"error": "body too large"})
            return
        try:
            data = json.loads(self.rfile.read(length) or b"null")
        except ValueError:
            self._send(400, {"error": "invalid JSON"})
            return
        text = data.get("text") if isinstance(data, dict) else None
        if not isinstance(text, str) or not text.strip():
            self._send(400, {"error": "'text' must be a non-empty string"})
            return
        if self.server.latency_s:
            time.sleep(self.server.latency_s)
        if self.server.next_request_should_fail():
            self._send(500, {"error": "simulated model failure"})
            return
        category, urgency, confidence = MODELS[self.server.model_name](text)
        self._send(200, {"category": category, "urgency": urgency, "confidence": confidence, "model": self.server.model_name})


class ModelServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port: int = 0, model: str = "keyword", latency_ms: float = 0.0, fail_every: int = 0) -> None:
        if model not in MODELS:
            raise ValueError(f"unknown model {model!r}; choose from {sorted(MODELS)}")
        super().__init__(("127.0.0.1", port), _Handler)
        self.model_name, self.latency_s, self.fail_every = model, latency_ms / 1000.0, fail_every
        self._count, self._lock = 0, threading.Lock()

    def next_request_should_fail(self) -> bool:
        if not self.fail_every:
            return False
        with self._lock:
            self._count += 1
            return self._count % self.fail_every == 0

    @property
    def url(self) -> str:
        return f"http://127.0.0.1:{self.server_address[1]}"

    def start(self) -> "ModelServer":
        threading.Thread(target=self.serve_forever, daemon=True).start()
        return self

    def stop(self) -> None:
        self.shutdown()
        self.server_close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Demo classifier server (mock models, synthetic use only). Binds to 127.0.0.1.")
    ap.add_argument("--port", type=int, default=18088)
    ap.add_argument("--model", default="keyword", choices=sorted(MODELS))
    ap.add_argument("--latency-ms", type=float, default=0.0)
    ap.add_argument("--fail-every", type=int, default=0, help="return HTTP 500 on every Nth request (0 = never)")
    a = ap.parse_args(argv)
    try:
        srv = ModelServer(a.port, a.model, a.latency_ms, a.fail_every)
    except OSError as exc:
        print(f"cannot listen on 127.0.0.1:{a.port}: {exc.strerror or exc} (already in use?). Choose another port with --port.", file=sys.stderr)
        return 2
    print(f"serving model '{a.model}' on {srv.url} (Ctrl+C to stop)")
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        srv.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
