#!/usr/bin/env python3
"""Simple local webhook receiver for Alertmanager notifications."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            data = json.loads(body)
            print("=== ALERT RECEIVED ===")
            print(json.dumps(data, indent=2))
        except Exception:
            print("Raw body:", body.decode("utf-8", errors="replace"))
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("Webhook receiver listening on port 8080")
    server.serve_forever()