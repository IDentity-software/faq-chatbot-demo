"""Sample FAQ for "Imisozi Safaris", a fictional Kigali safari company.

Everything here is demo content. Prices, policies and contact details are
samples, not real offers. A real client's FAQ replaces this file.

Each entry:
  id         short key
  topic      label shown under the answer
  questions  ways a traveller might ask it (the bot matches against these)
  keywords   extra words that point to this answer
  answer     the reply (plain text, line breaks allowed)
  related    ids to offer as follow-up chips
"""

COMPANY = {
    "name": "Imisozi Safaris",
    "tagline": "Gorilla treks and Rwanda safaris from Kigali",
    "is_fictional": True,
}

FAQ = [
    {
        "id": "gorilla_permit",
        "topic": "Gorilla permits",
        "questions": [
            "How much is a gorilla permit?",
            "What does gorilla trekking cost?",
            "Can you get me a gorilla permit?",
            "How do I book gorilla trekking in Volcanoes National Park?",
            "Are gorilla permits available in July?",
        ],
        "keywords": ["gorilla", "permit", "volcanoes", "musanze", "trekking", "trek", "silverback"],
        "answer": (
            "We book gorilla permits for Volcanoes National Park for you.\n\n"
            "Sample price: USD 1,500 per person per permit (set by the park authority, not by us). "
            "Permits sell out early from June to September, so we suggest booking 3 to 6 months ahead.\n\n"
            "To hold a permit we need each traveller's full name, nationality and passport number, "
            "and your preferred trekking date."
        ),
        "related": ["gorilla_age", "gorilla_fitness", "what_to_pack"],
    },
    {
        "id": "gorilla_age",
        "topic": "Age limits",
        "questions": [
            "What is the minimum age for gorilla trekking?",
            "Can my children do the gorilla trek?",
            "Can a 12 year old see the gorillas?",
        ],
        "keywords": ["age", "minimum", "kids", "children", "child", "teen", "old", "years"],
        "answer": (
            "Gorilla trekkers must be 15 or older on the day of the trek.\n\n"
            "Younger children are very welcome on our other trips: golden monkey visits (from 12), "
            "Akagera game drives (all ages) and the Kigali city tour."
        ),
        "related": ["family", "golden_monkeys", "akagera"],
    },
    {
        "id": "gorilla_fitness",
        "topic": "The trek itself",
        "questions": [
            "How long is the gorilla trek?",
            "How fit do I need to be for gorilla trekking?",
            "Is the gorilla hike difficult?",
            "How much time do you spend with the gorillas?",
        ],
        "keywords": ["fit", "fitness", "hike", "hiking", "difficult", "hard", "long", "hours", "walk", "porter"],
        "answer": (
            "Treks take anywhere from 1 to 6 hours return, depending on where the gorilla family is that day. "
            "Once you find them you spend one hour with the group.\n\n"
            "A moderate level of fitness is enough. The rangers match slower walkers with families that are "
            "usually closer, and you can hire a local porter at the park (sample: USD 20) to carry your bag "
            "and help on steep parts."
        ),
        "related": ["what_to_pack", "gorilla_permit"],
    },
    {
        "id": "best_time",
        "topic": "When to go",
        "questions": [
            "When is the best time to visit Rwanda?",
            "What is the weather like?",
            "Is it the rainy season?",
            "Which month is best for a safari?",
        ],
        "keywords": ["best", "time", "season", "weather", "rain", "rainy", "dry", "month", "when", "climate"],
        "answer": (
            "You can trek and go on safari all year.\n\n"
            "The long dry season (June to September) and the short dry season (December to February) "
            "are the easiest for hiking and game viewing. The rainy months (March to May, October to November) "
            "are greener, quieter and often better value, but trails get muddy."
        ),
        "related": ["what_to_pack", "gorilla_permit"],
    },
    {
        "id": "how_to_book",
        "topic": "Booking",
        "questions": [
            "How do I book a tour?",
            "How do I make a reservation?",
            "Do you need a deposit?",
            "I want to book a safari",
        ],
        "keywords": ["book", "booking", "reserve", "reservation", "deposit", "confirm", "itinerary", "quote"],
        "answer": (
            "Booking takes three steps:\n"
            "1. Tell us your dates, group size and what you'd like to see. We send a tailored itinerary and quote.\n"
            "2. Pay a 30% deposit to confirm (sample policy). Gorilla permits are paid in full when booked.\n"
            "3. Pay the balance 30 days before you arrive.\n\n"
            "Want me to connect you with our team to start a quote?"
        ),
        "related": ["payment", "cancellation", "talk_to_human"],
    },
    {
        "id": "cancellation",
        "topic": "Cancellations",
        "questions": [
            "What is your cancellation policy?",
            "Can I get a refund if I cancel?",
            "Can I change my dates?",
        ],
        "keywords": ["cancel", "cancellation", "refund", "change", "reschedule", "postpone", "dates"],
        "answer": (
            "Sample policy:\n"
            "- More than 60 days before arrival: full refund of the deposit, minus bank fees.\n"
            "- 30 to 60 days: 50% of the deposit is refunded.\n"
            "- Under 30 days: no refund, but we'll try to move your dates.\n\n"
            "Gorilla permits follow the park's own rules: they can't be refunded, but a date change is "
            "sometimes possible for a fee."
        ),
        "related": ["how_to_book", "talk_to_human"],
    },
    {
        "id": "payment",
        "topic": "Payment",
        "questions": [
            "How can I pay?",
            "Do you accept credit cards?",
            "Can I pay with mobile money?",
            "What currency are your prices in?",
        ],
        "keywords": ["pay", "payment", "card", "visa", "mastercard", "transfer", "bank", "momo", "mobile", "money", "currency", "usd", "dollars"],
        "answer": (
            "Our quotes are in US dollars. You can pay by bank transfer, card (Visa or Mastercard, "
            "sample 3.5% card fee) or MTN Mobile Money if you're in Rwanda.\n\n"
            "In Rwanda you'll mostly spend Rwandan francs (RWF); cards work in Kigali, cash is handy upcountry."
        ),
        "related": ["how_to_book", "tipping"],
    },
    {
        "id": "airport_pickup",
        "topic": "Airport pickup",
        "questions": [
            "Do you pick up from the airport?",
            "Is airport transfer included?",
            "How do I get from Kigali airport to my hotel?",
        ],
        "keywords": ["airport", "pickup", "pick", "transfer", "arrival", "flight", "kgl", "kanombe", "hotel"],
        "answer": (
            "Yes. Airport pickup and drop-off at Kigali International Airport are included in every "
            "multi-day tour. Your driver-guide meets you at arrivals with a name sign.\n\n"
            "Just send us your flight number once it's booked."
        ),
        "related": ["vehicle", "accommodation"],
    },
    {
        "id": "vehicle",
        "topic": "Transport",
        "questions": [
            "What vehicle do you use?",
            "How do we travel between parks?",
            "How far is Volcanoes National Park from Kigali?",
            "Is there a driver?",
        ],
        "keywords": ["car", "vehicle", "jeep", "4x4", "land", "cruiser", "drive", "driver", "guide", "far", "distance", "transport", "road"],
        "answer": (
            "You travel in a 4x4 safari Land Cruiser with a pop-up roof, driven by an English-speaking "
            "driver-guide (French on request). Bottled water and Wi-Fi on board.\n\n"
            "Rough drive times from Kigali: Volcanoes NP 2.5 hours, Akagera 2.5 hours, Lake Kivu 3 hours, "
            "Nyungwe Forest 5 to 6 hours."
        ),
        "related": ["airport_pickup", "akagera", "lake_kivu"],
    },
    {
        "id": "what_to_pack",
        "topic": "Packing list",
        "questions": [
            "What should I pack?",
            "What do I wear for gorilla trekking?",
            "Do I need hiking boots?",
            "What clothes should I bring?",
        ],
        "keywords": ["pack", "packing", "bring", "wear", "clothes", "boots", "shoes", "gloves", "rain", "jacket", "luggage", "bag"],
        "answer": (
            "For the trek: waterproof hiking boots, long trousers, a long-sleeved top, a light rain jacket, "
            "garden gloves (for nettles), a hat and a small backpack with water and snacks.\n\n"
            "For the rest of the trip: layers (mornings in the hills are cool), sun cream, insect repellent, "
            "binoculars and a camera. Plastic bags are banned in Rwanda, so pack in fabric or zip bags."
        ),
        "related": ["gorilla_fitness", "best_time"],
    },
    {
        "id": "akagera",
        "topic": "Akagera safari",
        "questions": [
            "Can I see the Big Five in Rwanda?",
            "Tell me about Akagera National Park",
            "Do you do game drives?",
            "Where can I see lions and elephants?",
        ],
        "keywords": ["akagera", "big", "five", "lion", "lions", "elephant", "rhino", "giraffe", "zebra", "game", "drive", "savannah", "wildlife"],
        "answer": (
            "Akagera National Park in eastern Rwanda is home to the Big Five: lion, leopard, elephant, "
            "buffalo and rhino, plus giraffe, zebra and hippos.\n\n"
            "Our sample 2-day Akagera safari includes a game drive, a boat trip on Lake Ihema and a night "
            "in a lodge. It also fits as a day trip from Kigali."
        ),
        "related": ["vehicle", "best_time", "how_to_book"],
    },
    {
        "id": "chimpanzees",
        "topic": "Nyungwe Forest",
        "questions": [
            "Can I see chimpanzees?",
            "Tell me about Nyungwe Forest",
            "Do you do the canopy walk?",
        ],
        "keywords": ["chimp", "chimps", "chimpanzee", "chimpanzees", "nyungwe", "canopy", "forest", "primates", "monkeys"],
        "answer": (
            "Yes. Nyungwe Forest in the south-west is Rwanda's best place for chimpanzee tracking and has "
            "the famous canopy walkway, a bridge 50 metres above the forest floor.\n\n"
            "Chimp tracking starts very early (around 5:30 am), so we usually plan 2 nights there."
        ),
        "related": ["golden_monkeys", "vehicle"],
    },
    {
        "id": "golden_monkeys",
        "topic": "Golden monkeys",
        "questions": [
            "Can we see golden monkeys?",
            "What else can I do in Volcanoes National Park?",
            "Is there a cheaper alternative to gorillas?",
        ],
        "keywords": ["golden", "monkey", "monkeys", "alternative", "cheaper", "dian", "fossey", "crater", "lakes"],
        "answer": (
            "Golden monkey trekking is a fun, lighter hike in the same bamboo forest as the gorillas "
            "(sample permit: USD 100, minimum age 12).\n\n"
            "Other options in Volcanoes NP: the hike to Dian Fossey's grave, the Twin Lakes of Burera and "
            "Ruhondo, and the Iby'Iwacu cultural village."
        ),
        "related": ["gorilla_permit", "gorilla_age"],
    },
    {
        "id": "kigali_tour",
        "topic": "Kigali city tour",
        "questions": [
            "Do you have a Kigali city tour?",
            "What can I do in Kigali?",
            "Can we visit the genocide memorial?",
            "I have one free day in Kigali",
        ],
        "keywords": ["kigali", "city", "tour", "memorial", "museum", "market", "kimironko", "nyamirambo", "art", "town"],
        "answer": (
            "Our half-day Kigali city tour includes the Kigali Genocide Memorial, Kimironko market, "
            "an art gallery, and coffee or lunch in the Nyamirambo neighbourhood.\n\n"
            "It's a good way to spend an arrival or departure day."
        ),
        "related": ["airport_pickup", "lake_kivu"],
    },
    {
        "id": "lake_kivu",
        "topic": "Lake Kivu",
        "questions": [
            "Can we relax at Lake Kivu?",
            "Do you go to Gisenyi or Rubavu?",
            "Can we add a beach day?",
        ],
        "keywords": ["kivu", "lake", "beach", "relax", "gisenyi", "rubavu", "kibuye", "karongi", "boat", "kayak", "swim"],
        "answer": (
            "Lake Kivu is a lovely way to end a trip: boat rides, kayaking, swimming and sunsets.\n\n"
            "Rubavu (Gisenyi) is just 1.5 hours from Volcanoes NP, so most guests add 1 or 2 nights there "
            "after their gorilla trek."
        ),
        "related": ["vehicle", "accommodation"],
    },
    {
        "id": "accommodation",
        "topic": "Where you stay",
        "questions": [
            "What hotels do you use?",
            "Do you have budget options?",
            "Can we stay in a luxury lodge?",
            "Is accommodation included?",
        ],
        "keywords": ["hotel", "hotels", "lodge", "lodges", "stay", "accommodation", "room", "budget", "luxury", "midrange", "camp"],
        "answer": (
            "Yes, accommodation is included in our tours. You choose the level:\n"
            "- Budget: clean, simple guesthouses.\n"
            "- Mid-range: comfortable lodges with views.\n"
            "- Luxury: high-end eco-lodges near the parks.\n\n"
            "Tell us your style and budget and we'll match the lodges to it."
        ),
        "related": ["how_to_book", "food"],
    },
    {
        "id": "visa",
        "topic": "Visas",
        "questions": [
            "Do I need a visa for Rwanda?",
            "Can I get a visa on arrival?",
            "What documents do I need to enter Rwanda?",
        ],
        "keywords": ["visa", "passport", "entry", "documents", "immigration", "border", "east", "african", "tourist"],
        "answer": (
            "Many nationalities can get a visa on arrival or apply online before they travel, and some "
            "don't need one at all. Rules change, so please check Rwanda's official immigration website "
            "for your passport.\n\n"
            "Your passport should be valid for at least 6 months after you arrive."
        ),
        "related": ["health", "airport_pickup"],
    },
    {
        "id": "health",
        "topic": "Health",
        "questions": [
            "Do I need vaccinations?",
            "Is there malaria in Rwanda?",
            "Do I need a yellow fever certificate?",
        ],
        "keywords": ["vaccine", "vaccines", "vaccination", "malaria", "yellow", "fever", "health", "doctor", "sick", "medical", "insurance"],
        "answer": (
            "Please see a travel clinic about 6 weeks before your trip. They'll advise on vaccines and "
            "malaria tablets for your route. A yellow fever certificate may be asked for, depending on "
            "where you're travelling from.\n\n"
            "We also recommend travel insurance that covers hiking."
        ),
        "related": ["visa", "what_to_pack"],
    },
    {
        "id": "safety",
        "topic": "Safety",
        "questions": [
            "Is Rwanda safe for tourists?",
            "Is it safe to travel alone?",
            "Is Kigali safe at night?",
        ],
        "keywords": ["safe", "safety", "danger", "dangerous", "secure", "security", "crime", "alone", "night", "women"],
        "answer": (
            "Rwanda is known as one of the safest and cleanest countries to travel in Africa, and Kigali "
            "is relaxed to walk around.\n\n"
            "Our guides are with you on every activity, and our team is reachable 24/7 while you travel."
        ),
        "related": ["solo", "talk_to_human"],
    },
    {
        "id": "solo",
        "topic": "Group size",
        "questions": [
            "Do you do private tours?",
            "Can I join a group tour?",
            "I am travelling alone",
            "What is the maximum group size?",
        ],
        "keywords": ["private", "group", "join", "solo", "alone", "single", "couple", "honeymoon", "size", "people"],
        "answer": (
            "All our tours are private: it's just you and your own guide, whether you're one person, "
            "a couple or a group.\n\n"
            "Solo travellers can ask to join a shared departure to split the vehicle cost. Each gorilla "
            "family is visited by at most 8 people a day."
        ),
        "related": ["how_to_book", "family"],
    },
    {
        "id": "family",
        "topic": "Families",
        "questions": [
            "Is Rwanda good for a family holiday?",
            "Do you have family friendly tours?",
            "We are travelling with kids",
        ],
        "keywords": ["family", "families", "kids", "children", "baby", "parents", "holiday"],
        "answer": (
            "Yes! Families love Akagera game drives, golden monkeys (from 12), Lake Kivu and the Kigali "
            "city tour. While parents trek to the gorillas, younger children can stay with a vetted "
            "sitter at the lodge.\n\n"
            "Child seats are available on request."
        ),
        "related": ["gorilla_age", "akagera", "lake_kivu"],
    },
    {
        "id": "food",
        "topic": "Food",
        "questions": [
            "Are meals included?",
            "Can you cater for vegetarians?",
            "I have a food allergy",
            "What is the food like?",
        ],
        "keywords": ["food", "meal", "meals", "eat", "vegetarian", "vegan", "halal", "gluten", "allergy", "diet", "dietary", "breakfast", "lunch", "dinner", "drinks"],
        "answer": (
            "Breakfast, lunch and dinner are included on safari days, and packed lunches on trek days.\n\n"
            "Vegetarian, vegan, halal and gluten-free meals are easy to arrange. Just tell us about any "
            "allergy when you book and we'll pass it to every lodge."
        ),
        "related": ["accommodation", "how_to_book"],
    },
    {
        "id": "tipping",
        "topic": "Tipping",
        "questions": [
            "Should I tip?",
            "How much do I tip the guide?",
            "Is tipping expected?",
        ],
        "keywords": ["tip", "tips", "tipping", "gratuity", "guide", "ranger", "porter"],
        "answer": (
            "Tipping is never required but always appreciated. As a rough guide (sample amounts): "
            "USD 10 to 20 per day for your driver-guide, and USD 10 to 15 for park rangers and porters."
        ),
        "related": ["payment", "gorilla_fitness"],
    },
    {
        "id": "photography",
        "topic": "Photos and drones",
        "questions": [
            "Can I take photos of the gorillas?",
            "Can I fly a drone?",
            "Is flash photography allowed?",
        ],
        "keywords": ["photo", "photos", "photography", "camera", "picture", "pictures", "drone", "flash", "video", "lens"],
        "answer": (
            "Photos are welcome, but flash is not allowed near the gorillas. A zoom lens isn't needed; "
            "you'll often be about 7 metres away.\n\n"
            "Drones need a special permit in Rwanda and are banned in national parks, so please leave yours at home."
        ),
        "related": ["what_to_pack", "gorilla_fitness"],
    },
    {
        "id": "languages",
        "topic": "Languages",
        "questions": [
            "What languages do your guides speak?",
            "Do you have French speaking guides?",
            "What language is spoken in Rwanda?",
        ],
        "keywords": ["language", "languages", "english", "french", "francais", "kinyarwanda", "swahili", "german", "speak"],
        "answer": (
            "Rwanda's official languages are Kinyarwanda, English, French and Swahili.\n\n"
            "All our guides speak English, and we have French-speaking guides on request (German with notice)."
        ),
        "related": ["vehicle", "talk_to_human"],
    },
    {
        "id": "talk_to_human",
        "topic": "Talk to the team",
        "questions": [
            "Can I talk to a person?",
            "How do I contact you?",
            "What is your WhatsApp number?",
            "What are your opening hours?",
            "I want to speak to someone",
        ],
        "keywords": ["human", "person", "agent", "someone", "contact", "call", "phone", "email", "whatsapp", "number", "office", "hours", "open", "speak", "talk"],
        "answer": (
            "Of course. Our team replies on WhatsApp and email from 8 am to 8 pm Kigali time, every day.\n\n"
            "In a live version, this button hands the chat straight to the company's WhatsApp with "
            "your question already filled in, so nobody has to repeat themselves."
        ),
        "related": ["how_to_book"],
        "handoff": True,
    },
]

SMALL_TALK = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "muraho", "mwaramutse", "bonjour", "good morning", "good afternoon", "good evening", "hola", "jambo"],
        "answer": (
            "Muraho! Welcome to Imisozi Safaris. I can answer questions about gorilla permits, safaris, "
            "booking, transport and what to pack. What would you like to know?"
        ),
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "thx", "murakoze", "merci", "great thanks", "perfect", "awesome"],
        "answer": "Murakoze! Anything else I can help with for your Rwanda trip?",
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "ciao", "murabeho"],
        "answer": "Murabeho! Have a wonderful time in Rwanda.",
    },
}

STARTER_QUESTIONS = [
    "How much is a gorilla permit?",
    "What should I pack?",
    "Do you pick up from the airport?",
    "Can I see the Big Five?",
]
