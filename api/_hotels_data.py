"""Sample FAQ for "Ikaze Garden Guesthouse", a fictional Kigali guesthouse.

Everything here is demo content. Rooms, rates, times and contact details are
samples, not real offers. A real hotel's FAQ replaces this file.

Same entry format as _faq_data.py (id, topic, questions, keywords, answer,
related). This bot answers only from these entries; anything it is unsure
about goes to reception instead of a guess.
"""

COMPANY = {
    "name": "Ikaze Garden Guesthouse",
    "tagline": "A quiet garden stay in Kigali",
    "is_fictional": True,
}

FAQ = [
    {
        "id": "check_in_out",
        "topic": "Check-in and check-out",
        "questions": [
            "What time is check-in?",
            "What time is check-out?",
            "Can I check in early?",
            "Can I check out late?",
            "Can you keep my luggage?",
            "I arrive late at night, is that okay?",
        ],
        "keywords": ["checkin", "checkout", "check", "arrive", "arrival", "early", "late", "luggage", "bags", "store", "departure", "time"],
        "answer": (
            "Our sample times:\n\n"
            "- Check-in: from 14:00\n"
            "- Check-out: by 11:00\n\n"
            "Early check-in and late check-out are often possible, depending on availability. "
            "We can keep your luggage free of charge, and the night desk is staffed until 23:00, "
            "so please tell us if you will arrive later."
        ),
        "related": ["book_room", "airport_transfer"],
    },
    {
        "id": "rooms_rates",
        "topic": "Rooms and rates",
        "questions": [
            "What rooms do you have?",
            "How much is a room per night?",
            "What are your prices?",
            "Do you have family rooms?",
            "Is there a single room?",
            "Is breakfast included in the rate?",
        ],
        "keywords": ["rooms", "room", "rate", "rates", "price", "prices", "cost", "night", "double", "single", "twin", "family", "suite", "cheap", "per"],
        "answer": (
            "Sample room types and nightly rates:\n\n"
            "- Garden single: 45 USD\n"
            "- Garden double or twin: 65 USD\n"
            "- Family room (up to 4 guests): 95 USD\n"
            "- Terrace suite: 120 USD\n\n"
            "Rates include breakfast, Wi-Fi and taxes. Longer stays and groups can get a better rate."
        ),
        "related": ["book_room", "breakfast_dining"],
    },
    {
        "id": "book_room",
        "topic": "Booking a room",
        "questions": [
            "How do I book a room?",
            "Do you have rooms available this weekend?",
            "Can I make a reservation?",
            "How do I check availability?",
            "Do I need to pay a deposit?",
            "Can I change my booking dates?",
            "Can I extend my stay?",
        ],
        "keywords": ["book", "booking", "reserve", "reservation", "availability", "available", "vacancy", "deposit", "dates", "change", "modify", "weekend", "stay", "extend", "extension"],
        "answer": (
            "You can book in three ways:\n\n"
            "1. Message reception on WhatsApp or by email with your dates and number of guests\n"
            "2. Use the booking form on our website\n"
            "3. Call reception between 07:00 and 21:00\n\n"
            "We confirm availability within a few hours. A sample deposit of one night secures a room, "
            "and dates can be changed free of charge up to 48 hours before arrival."
        ),
        "related": ["cancellation", "payment"],
    },
    {
        "id": "cancellation",
        "topic": "Cancellation policy",
        "questions": [
            "What is your cancellation policy?",
            "Can I cancel my booking?",
            "Do I get a refund if I cancel?",
            "What if I don't show up?",
            "What happens if I leave early?",
        ],
        "keywords": ["cancel", "cancellation", "refund", "refundable", "noshow", "policy", "penalty", "early", "leave", "money", "back"],
        "answer": (
            "Our sample cancellation policy:\n\n"
            "- Free cancellation up to 48 hours before check-in\n"
            "- Within 48 hours: the first night is charged\n"
            "- No-show: the full booking is charged\n\n"
            "If something unexpected happens, tell us as early as you can and we will do what we can to help."
        ),
        "related": ["book_room", "talk_to_reception"],
    },
    {
        "id": "breakfast_dining",
        "topic": "Breakfast and dining",
        "questions": [
            "Is breakfast included?",
            "What time is breakfast?",
            "Do you have a restaurant?",
            "Can you cater for vegetarians?",
            "Do you serve dinner?",
            "Can I get an early breakfast for my flight?",
        ],
        "keywords": ["breakfast", "restaurant", "dinner", "lunch", "food", "meals", "eat", "vegetarian", "vegan", "halal", "allergy", "menu", "coffee", "bar", "drinks"],
        "answer": (
            "Breakfast is included and served from 06:30 to 10:00 in the garden or on the terrace: "
            "fresh fruit, eggs, bread, local coffee and Rwandan tea.\n\n"
            "Lunch and dinner are available on request, with vegetarian and other dietary needs welcome. "
            "Leaving at dawn? We can pack an early breakfast box the night before."
        ),
        "related": ["rooms_rates", "airport_transfer"],
    },
    {
        "id": "wifi_amenities",
        "topic": "Wi-Fi and amenities",
        "questions": [
            "Do you have Wi-Fi?",
            "Is there hot water?",
            "Do the rooms have air conditioning?",
            "Do you have a laundry service?",
            "What facilities do you have?",
            "Is there a pool or a gym?",
        ],
        "keywords": ["wifi", "internet", "hot", "shower", "ac", "air", "conditioning", "laundry", "facilities", "amenities", "pool", "power", "generator", "electricity", "tv", "workspace"],
        "answer": (
            "Every room has free fast Wi-Fi, hot water, a mosquito net and a safe. "
            "We also have:\n\n"
            "- A garden and terrace with a quiet corner for working\n"
            "- Laundry service at a small charge\n"
            "- A backup generator, so power and Wi-Fi stay on during outages\n\n"
            "We do not have a swimming pool, gym or lift; rooms are on two floors, reached by stairs."
        ),
        "related": ["rooms_rates", "location"],
    },
    {
        "id": "airport_transfer",
        "topic": "Airport transfer",
        "questions": [
            "Do you offer airport pickup?",
            "How far are you from the airport?",
            "How much is a taxi from the airport?",
            "Can you arrange a ride to the bus station?",
            "Can you book a driver for me?",
        ],
        "keywords": ["airport", "transfer", "pickup", "pick", "taxi", "driver", "shuttle", "ride", "bus", "station", "transport", "car", "flight", "kgl"],
        "answer": (
            "Yes. We can meet you at Kigali International Airport (about 25 minutes away) "
            "for a sample fixed price of 25 USD per car, each way.\n\n"
            "Send us your flight number and arrival time and your driver will be waiting with a sign. "
            "We can also arrange rides to bus stations or day trips."
        ),
        "related": ["tours_local", "check_in_out"],
    },
    {
        "id": "location",
        "topic": "Location and directions",
        "questions": [
            "Where are you located?",
            "How do I find the guesthouse?",
            "Is it safe to walk around the area?",
            "What is nearby?",
            "How far are you from the city centre?",
            "Is there parking?",
            "Can I park my car at the guesthouse?",
        ],
        "keywords": ["where", "location", "located", "address", "directions", "find", "near", "nearby", "centre", "center", "city", "area", "safe", "walk", "map", "kacyiru", "kigali", "parking", "park"],
        "answer": (
            "Our sample guesthouse is in a quiet, leafy street in Kacyiru, Kigali, "
            "about 10 minutes by car from the city centre.\n\n"
            "Cafes, a pharmacy, a supermarket and moto-taxi stands are within a short walk. Free secure parking is available on site, "
            "and the neighbourhood is calm and well lit. We send a map pin once you book."
        ),
        "related": ["airport_transfer", "tours_local"],
    },
    {
        "id": "tours_local",
        "topic": "Tours and local tips",
        "questions": [
            "What is there to do in Kigali?",
            "Can you arrange a tour?",
            "Can you help me plan a trip to the gorillas?",
            "Do you arrange day trips?",
            "Can you recommend a restaurant?",
        ],
        "keywords": ["tour", "tours", "trip", "trips", "excursion", "activities", "do", "sightseeing", "gorilla", "gorillas", "genocide", "memorial", "museum", "lake", "kivu", "akagera", "recommend", "recommendations", "guide"],
        "answer": (
            "We are happy to help you plan. Popular sample trips from Kigali:\n\n"
            "- City tour and the Kigali Genocide Memorial (half day)\n"
            "- Lake Kivu, Akagera National Park or Volcanoes National Park for gorillas (1 to 3 days)\n"
            "- Coffee and craft visits with local guides\n\n"
            "Tell reception what you enjoy and we will suggest an itinerary, trusted drivers and a good dinner spot."
        ),
        "related": ["airport_transfer", "talk_to_reception"],
    },
    {
        "id": "payment",
        "topic": "Payment methods",
        "questions": [
            "How can I pay?",
            "Do you accept credit cards?",
            "Can I pay with mobile money?",
            "Which currencies do you accept?",
            "Can I pay in cash on arrival?",
        ],
        "keywords": ["pay", "payment", "paying", "card", "cards", "visa", "mastercard", "cash", "momo", "mobile", "money", "currency", "usd", "rwf", "dollars", "invoice", "receipt", "tax"],
        "answer": (
            "You can pay by Visa or Mastercard, mobile money (MTN MoMo, Airtel Money), bank transfer or cash "
            "in Rwandan francs or US dollars.\n\n"
            "A deposit can be paid online to confirm your booking, and the balance when you check in or out. "
            "We give a receipt for every payment."
        ),
        "related": ["book_room", "cancellation"],
    },
    {
        "id": "families_pets",
        "topic": "Children, pets and accessibility",
        "questions": [
            "Are children welcome?",
            "Do you allow pets?",
            "Do you have cots for babies?",
            "Is the guesthouse wheelchair accessible?",
            "Can I bring my dog?",
        ],
        "keywords": ["children", "child", "kids", "baby", "cot", "family", "pets", "pet", "dog", "cat", "wheelchair", "accessible", "accessibility", "disabled", "stairs", "ground"],
        "answer": (
            "Children are very welcome. Under 5s stay free, and we can add a cot or an extra bed to a family room.\n\n"
            "Pets are not allowed, but service animals are. Two garden rooms are on the ground floor, "
            "with step-free access to the garden and dining area."
        ),
        "related": ["rooms_rates", "wifi_amenities"],
    },
    {
        "id": "groups_events",
        "topic": "Groups, events and long stays",
        "questions": [
            "Do you take group bookings?",
            "Can I host a small meeting or event?",
            "Do you offer discounts for long stays?",
            "Can I rent the whole guesthouse?",
            "Do you have a meeting room?",
        ],
        "keywords": ["group", "groups", "event", "events", "meeting", "workshop", "wedding", "party", "conference", "long", "stay", "monthly", "discount", "whole", "exclusive", "retreat"],
        "answer": (
            "Yes. Our sample options:\n\n"
            "- Groups of 5 or more rooms: a group rate and one shared invoice\n"
            "- Small meetings and workshops for up to 20 people in the garden pavilion\n"
            "- Stays of 7 nights or more: a long-stay discount\n\n"
            "Send us your dates and group size and reception will prepare a quote."
        ),
        "related": ["book_room", "talk_to_reception"],
    },
    {
        "id": "talk_to_reception",
        "topic": "Talk to reception",
        "questions": [
            "Can I talk to a person?",
            "I want to speak to reception",
            "How do I contact the guesthouse?",
            "What is your phone number?",
            "What is your email address?",
        ],
        "keywords": ["person", "human", "reception", "receptionist", "contact", "phone", "call", "whatsapp", "email", "number", "staff", "speak", "someone", "manager"],
        "answer": (
            "Of course. Reception is open from 07:00 to 21:00 and can help with bookings, special requests and anything else.\n\n"
            "In the live version this button opens the guesthouse's WhatsApp with your question already typed. "
            "This guesthouse is fictional, so nothing is sent."
        ),
        "related": ["book_room", "check_in_out"],
        "handoff": True,
    },
]

SMALL_TALK = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "muraho", "mwaramutse", "bonjour", "good morning", "good afternoon", "good evening", "hola"],
        "answer": (
            "Muraho, and welcome to Ikaze Garden Guesthouse! I can answer questions about rooms and rates, "
            "booking, check-in, breakfast, airport pickups and things to do in Kigali. What would you like to know?"
        ),
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "thx", "murakoze", "merci", "great thanks", "perfect", "awesome"],
        "answer": "Murakoze! Is there anything else I can help you with for your stay?",
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "ciao", "murabeho"],
        "answer": "Murabeho! We hope to welcome you soon.",
    },
}

STARTER_QUESTIONS = [
    "What time is check-in?",
    "How much is a room per night?",
    "Do you offer airport pickup?",
    "What is your cancellation policy?",
]

# Words a guest may use -> the word this FAQ uses.
SYNONYMS = {
    "checkin": "checkin", "checkout": "checkout", "arrival": "arrive", "arriving": "arrive", "arrives": "arrive",
    "departure": "checkout", "depart": "checkout", "bags": "luggage", "baggage": "luggage", "suitcase": "luggage", "suitcases": "luggage",
    "prices": "price", "pricing": "price", "cost": "price", "costs": "price", "charge": "price", "charges": "price", "fee": "price", "fees": "price",
    "rate": "price", "rates": "price", "tariff": "price", "expensive": "price", "cheap": "price", "much": "price",
    "bedroom": "room", "bedrooms": "room", "accommodation": "room", "lodging": "room", "twin": "double",
    "reserve": "book", "reserving": "book", "booking": "book", "bookings": "book", "booked": "book", "reservation": "book", "reservations": "book",
    "available": "availability", "vacancies": "availability", "vacancy": "availability", "free": "availability",
    "cancelling": "cancel", "canceling": "cancel", "cancelled": "cancel", "cancellation": "cancel", "cancelation": "cancel",
    "refunds": "refund", "refunded": "refund", "reimburse": "refund", "reimbursement": "refund", "noshow": "cancel",
    "meal": "breakfast", "meals": "breakfast", "morning": "breakfast", "restaurants": "restaurant", "dinner": "restaurant", "lunch": "restaurant",
    "food": "restaurant", "eat": "restaurant", "eating": "restaurant", "vegetarians": "vegetarian", "vegan": "vegetarian", "diet": "vegetarian",
    "dietary": "vegetarian", "allergies": "vegetarian", "allergic": "vegetarian",
    "wi-fi": "wifi", "wireless": "wifi", "internet": "wifi", "connection": "wifi", "network": "wifi", "password": "wifi",
    "washing": "laundry", "wash": "laundry", "clothes": "laundry", "facility": "amenities", "facilities": "amenities", "amenity": "amenities",
    "swimming": "pool", "aircon": "air", "heating": "air", "fan": "air",
    "pickup": "airport", "pick-up": "airport", "shuttle": "airport", "transfer": "airport", "transfers": "airport", "taxi": "airport", "taxis": "airport",
    "driver": "airport", "drivers": "airport", "flight": "airport", "flights": "airport", "plane": "airport",
    "address": "location", "located": "location", "directions": "location", "neighbourhood": "location", "neighborhood": "location",
    "downtown": "location", "far": "location", "close": "location",
    "excursion": "tour", "excursions": "tour", "tours": "tour", "trip": "tour", "trips": "tour", "sightseeing": "tour",
    "activities": "tour", "gorillas": "tour", "gorilla": "tour", "safari": "tour", "attractions": "tour", "sights": "tour",
    "paying": "payment", "pay": "payment", "payments": "payment", "cards": "card", "credit": "card", "visa": "card", "mastercard": "card",
    "cash": "payment", "momo": "payment", "currency": "payment", "currencies": "payment", "dollars": "payment", "usd": "payment", "rwf": "payment",
    "kids": "children", "kid": "children", "child": "children", "baby": "children", "babies": "children", "toddler": "children", "infant": "children",
    "dog": "pets", "dogs": "pets", "cat": "pets", "cats": "pets", "pet": "pets",
    "wheelchair": "accessible", "disability": "accessible", "disabled": "accessible", "mobility": "accessible", "accessibility": "accessible",
    "groups": "group", "workshop": "event", "workshops": "event", "meeting": "event", "meetings": "event", "events": "event", "wedding": "event",
    "conference": "event", "party": "event", "discounts": "discount", "monthly": "long", "weeks": "long", "week": "long",
    "human": "person", "someone": "person", "staff": "person", "receptionist": "reception", "manager": "reception", "owner": "reception",
    "phone": "contact", "call": "contact", "whatsapp": "contact", "email": "contact", "number": "contact",
}

# Wording that differs from the safari demo.
MESSAGES = {
    "empty_answer": "Type a question about your stay and I'll do my best to help.",
    "fallback_answer": (
        "I'm not sure I have the right answer to that, and I'd rather not guess. "
        "I can pass your question to reception, or you can pick one of these topics."
    ),
    "fallback_suggestions": ["How do I book a room?", "Can I talk to a person?"],
}
