import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "api"))
from _engine import FaqBot  # noqa: E402
import _ngo_data as ngo  # noqa: E402
import chat  # noqa: E402

BOT = FaqBot(ngo.FAQ, ngo.SMALL_TALK, synonyms=ngo.SYNONYMS, messages=ngo.MESSAGES)

CASES = {
    "what does your organisation do": "about_mission",
    "what programmes do you run": "programmes",
    "how can i donate": "donate",
    "can i give monthly": "donate",
    "do you accept mobile money": "donate",
    "where does my money go": "where_money_goes",
    "how much goes to admin": "where_money_goes",
    "will i get a receipt": "tax_receipt",
    "can i volunteer": "volunteer",
    "how does child sponsorship work": "sponsor_child",
    "can my company partner with you": "corporate_partner",
    "can i donate old laptops": "in_kind",
    "where is your office": "visit_us",
    "are you hiring": "jobs_internships",
    "how do i report a concern": "safeguarding",
    "i am a journalist": "media_press",
    "can i talk to a person": "talk_to_person",
}


class NgoBotTests(unittest.TestCase):
    def test_known_questions(self):
        for question, expected in CASES.items():
            with self.subTest(question):
                self.assertEqual(BOT.answer(question).get("id"), expected)

    def test_unrelated_question_falls_back(self):
        self.assertEqual(BOT.answer("what is the capital of france")["type"], "fallback")

    def test_related_ids_exist(self):
        ids = {e["id"] for e in ngo.FAQ}
        for e in ngo.FAQ:
            self.assertTrue(set(e["related"]) <= ids, e["id"])

    def test_api_routes_ngo(self):
        self.assertIn("ngo", chat.BOTS)
        self.assertEqual(chat.BOTS["ngo"].answer("how can i donate")["id"], "donate")
        self.assertEqual(chat.DEFAULT_BOT, "safari")


if __name__ == "__main__":
    unittest.main()
