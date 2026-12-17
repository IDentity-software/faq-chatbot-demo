import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "api"))
from _engine import FaqBot  # noqa: E402
import _clinic_data as clinic  # noqa: E402
import chat  # noqa: E402

BOT = FaqBot(clinic.FAQ, clinic.SMALL_TALK, synonyms=clinic.SYNONYMS, messages=clinic.MESSAGES)

CASES = {
    "what time do you open": "opening_hours",
    "are you open on sunday": "opening_hours",
    "how do i book an appointment": "book_appointment",
    "can i just walk in": "book_appointment",
    "do you accept RAMA insurance": "insurance",
    "where are you located": "location",
    "is there parking": "location",
    "i need an ambulance": "emergency",
    "i have chest pain and can't breathe": "emergency",
    "what medicine should i take for a headache": "no_medical_advice",
    "can you diagnose my rash": "no_medical_advice",
    "what services do you offer": "services",
    "how much does a consultation cost": "prices",
    "what should i bring": "what_to_bring",
    "can i talk to a person": "talk_to_person",
}


class ClinicBotTests(unittest.TestCase):
    def test_known_questions(self):
        for question, expected in CASES.items():
            with self.subTest(question):
                self.assertEqual(BOT.answer(question).get("id"), expected)

    def test_unrelated_question_falls_back_with_safety_note(self):
        reply = BOT.answer("what is the capital of france")
        self.assertEqual(reply["type"], "fallback")
        self.assertIn("medical advice", reply["answer"])
        self.assertIn("112", reply["answer"])

    def test_emergency_and_advice_answers_never_advise(self):
        self.assertIn("can't give medical advice", clinic.FAQ[[e["id"] for e in clinic.FAQ].index("no_medical_advice")]["answer"])
        self.assertIn("emergency number", BOT.answer("this is an emergency")["answer"])

    def test_api_routes_bots_and_defaults_to_safari(self):
        self.assertTrue({"safari", "clinic"} <= set(chat.BOTS))
        self.assertEqual(chat.BOTS["safari"].answer("how much is a gorilla permit")["id"], "gorilla_permit")
        self.assertEqual(chat.BOTS["clinic"].answer("what time do you open")["id"], "opening_hours")
        self.assertEqual(chat.DEFAULT_BOT, "safari")


if __name__ == "__main__":
    unittest.main()
