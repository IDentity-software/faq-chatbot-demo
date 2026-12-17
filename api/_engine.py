"""FAQ retrieval engine: answers only from the client's FAQ.

Pure Python standard library, no paid API key and no model download.

How it works:
1. Every FAQ entry becomes a small document (its sample questions,
   its keywords and its topic).
2. Words are lower-cased, lightly stemmed and mapped through a synonym list.
3. Misspelt words are corrected against the FAQ's own vocabulary (difflib).
4. TF-IDF vectors and cosine similarity rank the entries.
5. Below a confidence threshold the bot says it isn't sure, offers the
   closest topics and the hand-off to a human, instead of guessing.
"""

from __future__ import annotations

import math
import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher, get_close_matches

STOPWORDS = set(
    """a an the and or but if of to in on at for from by with about into over after before
    is are was were be been being am do does did done have has had having i me my we our us you your
    it its this that these those there here what which who whom how when where why can could would
    should will shall may might must just so very too also any some all much many more most
    please hi hello tell know want need like get got go going im ill id ive dont cant
    """.split()
)

# Words a traveller may use -> the word the FAQ uses.
SYNONYMS = {
    "price": "cost", "prices": "cost", "cost": "cost", "costs": "cost", "fee": "cost", "fees": "cost",
    "expensive": "cost", "cheap": "cheaper", "rate": "cost", "rates": "cost", "charge": "cost",
    "gorillas": "gorilla", "apes": "gorilla", "ape": "gorilla",
    "permits": "permit", "ticket": "permit", "tickets": "permit", "license": "permit", "licence": "permit",
    "kid": "child", "kids": "child", "children": "child", "baby": "child", "babies": "child", "toddler": "child",
    "teenager": "teen", "teenagers": "teen",
    "pickup": "pickup", "collect": "pickup", "fetch": "pickup",
    "airport": "airport", "flight": "airport", "flights": "airport", "landing": "airport",
    "car": "vehicle", "cars": "vehicle", "jeep": "vehicle", "jeeps": "vehicle", "van": "vehicle", "bus": "vehicle",
    "transport": "vehicle", "transportation": "vehicle", "drive": "vehicle", "driving": "vehicle",
    "hotel": "accommodation", "hotels": "accommodation", "lodge": "accommodation", "lodges": "accommodation",
    "stay": "accommodation", "sleep": "accommodation", "room": "accommodation", "rooms": "accommodation",
    "camp": "accommodation", "camping": "accommodation", "guesthouse": "accommodation",
    "refund": "cancel", "refunds": "cancel", "cancellation": "cancel", "cancelling": "cancel", "canceling": "cancel",
    "reschedule": "cancel", "postpone": "cancel",
    "reserve": "book", "reservation": "book", "reservations": "book", "booking": "book", "bookings": "book",
    "deposit": "book", "quote": "book",
    "pay": "payment", "paying": "payment", "payments": "payment", "card": "payment", "cards": "payment",
    "momo": "payment", "visa_card": "payment", "mastercard": "payment",
    "clothes": "pack", "clothing": "pack", "wear": "pack", "outfit": "pack", "packing": "pack", "bring": "pack",
    "luggage": "pack", "shoes": "boots", "boot": "boots",
    "weather": "season", "rain": "season", "rainy": "season", "dry": "season", "climate": "season", "month": "season",
    "months": "season",
    "lions": "lion", "elephants": "elephant", "rhinos": "rhino", "giraffes": "giraffe", "zebras": "zebra",
    "chimps": "chimpanzee", "chimp": "chimpanzee", "chimpanzees": "chimpanzee",
    "monkeys": "monkey",
    "vaccines": "vaccine", "vaccination": "vaccine", "vaccinations": "vaccine", "shots": "vaccine", "jabs": "vaccine",
    "photos": "photo", "pictures": "photo", "picture": "photo", "photography": "photo", "camera": "photo",
    "drones": "drone",
    "tip": "tip", "tips": "tip", "tipping": "tip", "gratuity": "tip",
    "vegetarian": "dietary", "vegan": "dietary", "halal": "dietary", "gluten": "dietary", "allergy": "dietary",
    "allergies": "dietary", "diet": "dietary",
    "meal": "food", "meals": "food", "eat": "food", "eating": "food", "breakfast": "food", "lunch": "food", "dinner": "food",
    "human": "person", "agent": "person", "someone": "person", "staff": "person", "team": "person", "people": "person",
    "phone": "contact", "call": "contact", "email": "contact", "whatsapp": "contact", "number": "contact",
    "dangerous": "safe", "danger": "safe", "safety": "safe", "secure": "safe", "crime": "safe",
    "alone": "solo", "single": "solo", "myself": "solo",
    "hike": "trek", "hiking": "trek", "walk": "trek", "walking": "trek", "trekking": "trek", "climb": "trek",
    "difficult": "fit", "hard": "fit", "tough": "fit", "fitness": "fit", "strenuous": "fit",
    "languages": "language", "francais": "french", "francophone": "french",
}

TOKEN_RE = re.compile(r"[a-z0-9]+")
THRESHOLD = 0.18        # below this the bot hands off instead of guessing
SUGGEST_THRESHOLD = 0.06


def _strip_accents(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def _stem(word: str) -> str:
    for suffix in ("ing", "ies", "ed", "es", "s"):
        if len(word) > len(suffix) + 3 and word.endswith(suffix):
            if suffix == "ies":
                return word[: -3] + "y"
            return word[: -len(suffix)]
    return word


def normalise(word: str, synonyms: dict[str, str] | None = None) -> str:
    syn = SYNONYMS if synonyms is None else synonyms
    word = syn.get(word, word)
    return syn.get(_stem(word), _stem(word))


def tokenize(text: str, synonyms: dict[str, str] | None = None) -> list[str]:
    words = TOKEN_RE.findall(_strip_accents(text.lower().replace("4x4", "fourbyfour")))
    return [normalise(w, synonyms) for w in words if w not in STOPWORDS and len(w) > 1]


# Wording used when a bot doesn't supply its own (this is the safari demo's wording).
DEFAULT_MESSAGES = {
    "empty_answer": "Type a question about your Rwanda trip and I'll do my best to help.",
    "fallback_answer": (
        "I'm not sure I have the right answer to that, and I'd rather not guess. "
        "I can pass your question to our team, or you can pick one of these topics."
    ),
    "fallback_suggestions": ["How do I book a tour?", "Can I talk to a person?"],
}


class FaqBot:
    def __init__(self, faq: list[dict], small_talk: dict | None = None, *,
                 synonyms: dict[str, str] | None = None, messages: dict | None = None):
        # synonyms / messages let another business reuse the engine with its own
        # vocabulary and wording; both default to the safari demo's.
        self.synonyms = SYNONYMS if synonyms is None else synonyms
        self.messages = {**DEFAULT_MESSAGES, **(messages or {})}
        self.faq = faq
        self.by_id = {e["id"]: e for e in faq}
        self.small_talk = small_talk or {}
        docs = []
        for entry in faq:
            text = " ".join(entry["questions"]) + " " + " ".join(entry.get("keywords", [])) + " " + entry["topic"]
            # Keywords and topic count twice: they are the strongest signal.
            text += " " + " ".join(entry.get("keywords", [])) + " " + entry["topic"]
            docs.append(Counter(tokenize(text, self.synonyms)))
        n = len(docs)
        df = Counter(term for doc in docs for term in doc)
        self.idf = {t: math.log((1 + n) / (1 + c)) + 1.0 for t, c in df.items()}
        self.vocab = sorted(self.idf)
        self.vectors = [self._weigh(doc) for doc in docs]

    # ---- vector helpers -------------------------------------------------
    def _weigh(self, counts: Counter) -> dict[str, float]:
        vec = {t: (1 + math.log(c)) * self.idf.get(t, 0.0) for t, c in counts.items()}
        norm = math.sqrt(sum(v * v for v in vec.values())) or 1.0
        return {t: v / norm for t, v in vec.items()}

    def _correct(self, tokens: list[str]) -> tuple[list[str], dict[str, str]]:
        fixed, changes = [], {}
        for t in tokens:
            if t in self.idf or t.isdigit() or len(t) < 4:
                fixed.append(t)
                continue
            match = get_close_matches(t, self.vocab, n=1, cutoff=0.8)
            if match:
                fixed.append(match[0])
                changes[t] = match[0]
            else:
                fixed.append(t)
        return fixed, changes

    def _small_talk(self, text: str) -> str | None:
        clean = " ".join(TOKEN_RE.findall(_strip_accents(text.lower())))
        if not clean or len(clean.split()) > 4:
            return None
        for item in self.small_talk.values():
            for p in item["patterns"]:
                if clean == p or clean.startswith(p + " ") or SequenceMatcher(None, clean, p).ratio() > 0.85:
                    return item["answer"]
        return None

    def rank(self, text: str) -> tuple[list[tuple[float, dict]], dict[str, str]]:
        tokens, changes = self._correct(tokenize(text, self.synonyms))
        if not tokens:
            return [], changes
        q = self._weigh(Counter(tokens))
        scored = []
        for entry, vec in zip(self.faq, self.vectors):
            score = sum(w * vec.get(t, 0.0) for t, w in q.items())
            # Small boost when the question is almost one of the sample questions.
            best_q = max(SequenceMatcher(None, text.lower(), s.lower()).ratio() for s in entry["questions"])
            if best_q > 0.75:
                score += 0.25 * best_q
            scored.append((score, entry))
        scored.sort(key=lambda x: x[0], reverse=True)
        return scored, changes

    # ---- public API -----------------------------------------------------
    def answer(self, text: str) -> dict:
        text = (text or "").strip()[:500]
        if not text:
            return {"type": "empty", "answer": self.messages["empty_answer"],
                    "suggestions": [], "confidence": 0.0}

        chat = self._small_talk(text)
        if chat:
            return {"type": "small_talk", "answer": chat, "confidence": 1.0, "suggestions": []}

        ranked, changes = self.rank(text)
        if not ranked or ranked[0][0] < THRESHOLD:
            close = [e for s, e in ranked[:3] if s >= SUGGEST_THRESHOLD]
            return {
                "type": "fallback",
                "answer": self.messages["fallback_answer"],
                "confidence": round(ranked[0][0], 3) if ranked else 0.0,
                "suggestions": [e["questions"][0] for e in close] or list(self.messages["fallback_suggestions"]),
                "handoff": True,
                "corrected": changes,
            }

        score, best = ranked[0]
        related = [self.by_id[r]["questions"][0] for r in best.get("related", []) if r in self.by_id]
        return {
            "type": "answer",
            "id": best["id"],
            "topic": best["topic"],
            "answer": best["answer"],
            "confidence": round(min(score, 1.0), 3),
            "suggestions": related[:3],
            "handoff": bool(best.get("handoff")),
            "corrected": changes,
        }
