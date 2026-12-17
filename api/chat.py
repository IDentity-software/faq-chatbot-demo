"""Vercel Python serverless function: POST /api/chat  {"message": "..."}.

GET /api/chat returns the company info and starter questions.
"""

import json
import os
import sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _engine import FaqBot  # noqa: E402
from _faq_data import COMPANY, FAQ, SMALL_TALK, STARTER_QUESTIONS  # noqa: E402

BOT = FaqBot(FAQ, SMALL_TALK)
MAX_BODY = 4096


class handler(BaseHTTPRequestHandler):
    def _send(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self._send(200, {"company": COMPANY, "starters": STARTER_QUESTIONS,
                         "topics": sorted({e["topic"] for e in FAQ})})

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_BODY:
            self._send(400, {"error": "Send a JSON body like {\"message\": \"...\"}."})
            return
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            message = str(data.get("message", ""))
        except (ValueError, AttributeError):
            self._send(400, {"error": "Invalid JSON."})
            return
        self._send(200, BOT.answer(message))

    def log_message(self, *args):  # keep serverless logs quiet
        pass
