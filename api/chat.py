"""Vercel Python serverless function: POST /api/chat  {"message": "...", "bot": "safari"}.

One backend serves every demo. "bot" picks which FAQ answers; it is optional and
defaults to "safari", so existing callers keep working unchanged.

GET /api/chat[?bot=clinic|ngo|hotels] returns the company info and starter questions.
"""

import json
import os
import sys
from http.server import BaseHTTPRequestHandler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from urllib.parse import parse_qs, urlparse  # noqa: E402

import _clinic_data  # noqa: E402
import _faq_data  # noqa: E402
import _hotels_data  # noqa: E402
import _ngo_data  # noqa: E402
from _engine import FaqBot  # noqa: E402

DEFAULT_BOT = "safari"
# Add a new category by adding a data module with FAQ, SMALL_TALK, COMPANY and
# STARTER_QUESTIONS (and optionally SYNONYMS / MESSAGES), then registering it here.
DATASETS = {"safari": _faq_data, "clinic": _clinic_data, "ngo": _ngo_data, "hotels": _hotels_data}
BOTS = {
    name: FaqBot(
        mod.FAQ,
        mod.SMALL_TALK,
        synonyms=getattr(mod, "SYNONYMS", None),
        messages=getattr(mod, "MESSAGES", None),
    )
    for name, mod in DATASETS.items()
}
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
        name = parse_qs(urlparse(self.path).query).get("bot", [DEFAULT_BOT])[0]
        data = DATASETS.get(name)
        if data is None:
            self._send(400, {"error": "Unknown bot."})
            return
        self._send(200, {"company": data.COMPANY, "starters": data.STARTER_QUESTIONS,
                         "topics": sorted({e["topic"] for e in data.FAQ})})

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
            name = str(data.get("bot") or DEFAULT_BOT)
        except (ValueError, AttributeError):
            self._send(400, {"error": "Invalid JSON."})
            return
        bot = BOTS.get(name)
        if bot is None:
            self._send(400, {"error": "Unknown bot."})
            return
        self._send(200, bot.answer(message))

    def log_message(self, *args):  # keep serverless logs quiet
        pass
