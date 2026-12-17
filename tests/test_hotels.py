import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "api"))
from _engine import FaqBot  # noqa: E402
import _hotels_data as hotels  # noqa: E402
import chat  # noqa: E402

BOT = FaqBot(hotels.FAQ, hotels.SMALL_TALK, synonyms=hotels.SYNONYMS, messages=hotels.MESSAGES)

CASES = {
    "what time is check in": "check_in_out",
    "can i check out late": "check_in_out",
    "can you store my luggage": "check_in_out",
    "how much is a room": "rooms_rates",
    "do you have family rooms": "rooms_rates",
    "how do i book a room": "book_room",
    "do you have availability this weekend": "book_room",
    "what is your cancellation policy": "cancellation",
    "can i get a refund": "cancellation",
    "is breakfast included": "breakfast_dining",
    "do you have vegetarian food": "breakfast_dining",
    "is there wifi": "wifi_amenities",
    "do you do laundry": "wifi_amenities",
    "do you offer airport pickup": "airport_transfer",
    "where are you located": "location",
    "can you arrange a gorilla trip": "tours_local",
    "do you accept credit cards": "payment",
    "can i pay with momo": "payment",
    "are pets allowed": "families_pets",
    "do you have cots for babies": "families_pets",
    "can we host a small workshop": "groups_events",
    "can i talk to a person": "talk_to_reception",
}


class HotelsBotTests(unittest.TestCase):
    def test_known_questions(self):
        for question, expected in CASES.items():
            with self.subTest(question):
                self.assertEqual(BOT.answer(question).get("id"), expected)

    def test_unrelated_question_falls_back(self):
        self.assertEqual(BOT.answer("what is the capital of france")["type"], "fallback")

    def test_related_ids_exist(self):
        ids = {e["id"] for e in hotels.FAQ}
        for e in hotels.FAQ:
            self.assertTrue(set(e["related"]) <= ids, e["id"])

    def test_every_listed_question_finds_its_own_entry(self):
        for e in hotels.FAQ:
            for q in e["questions"]:
                with self.subTest(q):
                    self.assertEqual(BOT.answer(q).get("id"), e["id"])

    def test_api_routes_hotels(self):
        self.assertIn("hotels", chat.BOTS)
        self.assertEqual(chat.BOTS["hotels"].answer("what time is check in")["id"], "check_in_out")
        self.assertEqual(chat.DEFAULT_BOT, "safari")


if __name__ == "__main__":
    unittest.main()
