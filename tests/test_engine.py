import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "api"))
from _engine import FaqBot  # noqa: E402
from _faq_data import FAQ, SMALL_TALK  # noqa: E402

BOT = FaqBot(FAQ, SMALL_TALK)

CASES = {
    "how much does it cost to see gorillas": "gorilla_permit",
    "gorila permit price?": "gorilla_permit",
    "can my 10 year old trek": "gorilla_age",
    "what shoes do i need": "what_to_pack",
    "will you collect us at the airport": "airport_pickup",
    "is it safe": "safety",
    "refund policy": "cancellation",
    "do you take mobile money": "payment",
    "best month to go": "best_time",
    "where can i see lions": "akagera",
    "chimps": "chimpanzees",
    "vegan food?": "food",
    "i want to talk to a human": "talk_to_human",
    "how long is the hike": "gorilla_fitness",
    "do i need a visa": "visa",
    "can i fly my drone": "photography",
    "how do i book": "how_to_book",
    "luxury lodges": "accommodation",
    "how much to tip the guide": "tipping",
}


class EngineTest(unittest.TestCase):
    def test_matches(self):
        for q, expected in CASES.items():
            with self.subTest(q=q):
                self.assertEqual(BOT.answer(q).get("id"), expected)

    def test_off_topic_hands_off(self):
        for q in ["do you sell bitcoin", "what is the capital of france"]:
            r = BOT.answer(q)
            self.assertEqual(r["type"], "fallback")
            self.assertTrue(r["handoff"])

    def test_small_talk(self):
        for q in ["hi", "Muraho", "thanks!"]:
            self.assertEqual(BOT.answer(q)["type"], "small_talk")

    def test_every_faq_entry_finds_itself(self):
        for entry in FAQ:
            for q in entry["questions"]:
                with self.subTest(q=q):
                    self.assertEqual(BOT.answer(q).get("id"), entry["id"])


if __name__ == "__main__":
    unittest.main()
