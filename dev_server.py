"""Run the demo locally: python3 dev_server.py  ->  http://localhost:8000

Serves index.html and routes /api/chat to the same handler Vercel runs.
"""
import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "api"))
from chat import handler as ChatHandler  # noqa: E402


class DevHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def _is_api(self):
        return self.path.split("?")[0] == "/api/chat"

    def do_GET(self):
        if self._is_api():
            return ChatHandler.do_GET(self)
        return super().do_GET()

    def do_POST(self):
        if self._is_api():
            return ChatHandler.do_POST(self)
        self.send_error(404)

    _send = ChatHandler._send


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print(f"Demo running on http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), DevHandler).serve_forever()
