import json
import os
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = os.environ.get("HOST", "0.0.0.0")
PORT = int(os.environ.get("PORT", "8088"))


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, body=None):
        data = json.dumps(body).encode() if body is not None else b""
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/healthz":
            self.reply(200)
        else:
            self.reply(404, {"message": "not found"})

    def do_POST(self):
        if self.path != "/api/push":
            self.reply(404, {"message": "not found"})
            return

        raw = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        try:
            payload = json.loads(raw)
            notifications = payload["notifications"]
            assert isinstance(notifications, list) and notifications
        except (ValueError, KeyError, TypeError, AssertionError):
            print(f"{datetime.now():%H:%M:%S} REJECTED {raw[:500]!r}", flush=True)
            self.reply(400, {"message": "body needs a non-empty 'notifications' list"})
            return

        print(f"{datetime.now():%H:%M:%S} PUSH {json.dumps(payload)}", flush=True)
        self.reply(200, {"counts": len(notifications), "logs": [], "success": "ok"})


if __name__ == "__main__":
    print(
        f"gorush-fake listening on {HOST}:{PORT}, prints every push, sends nothing",
        flush=True,
    )
    ThreadingHTTPServer((HOST, PORT), Handler).serve_forever()
