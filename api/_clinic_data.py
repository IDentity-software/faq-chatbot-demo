"""Sample FAQ for "Amahoro Family Clinic", a fictional Kigali clinic.

Everything here is demo content. Hours, prices, insurers and contact details
are samples, not real offers. A real clinic's FAQ replaces this file.

Same entry format as _faq_data.py (id, topic, questions, keywords, answer,
related). This bot answers only from these entries and never gives medical
advice: symptom questions get a short "I can't advise" answer, and anything
urgent points to emergency services.
"""

COMPANY = {
    "name": "Amahoro Family Clinic",
    "tagline": "Family healthcare in Kigali",
    "is_fictional": True,
}

EMERGENCY_NOTE = (
    "If this is an emergency, call the emergency number (112 in Rwanda) "
    "or go straight to the nearest hospital."
)

FAQ = [
    {
        "id": "opening_hours",
        "topic": "Opening hours",
        "questions": [
            "What are your opening hours?",
            "What time do you open?",
            "When do you close?",
            "Are you open on Saturday?",
            "Are you open on Sundays?",
        ],
        "keywords": ["hours", "open", "opening", "close", "closing", "closed", "time", "weekend", "saturday", "sunday", "holiday"],
        "answer": (
            "Our sample opening hours:\n\n"
            "- Monday to Friday: 08:00 to 18:00\n"
            "- Saturday: 08:00 to 13:00\n"
            "- Sunday and public holidays: closed\n\n"
            "Outside these hours, please see the emergency information if it's urgent."
        ),
        "related": ["book_appointment", "emergency"],
    },
    {
        "id": "book_appointment",
        "topic": "Booking appointments",
        "questions": [
            "How do I book an appointment?",
            "Can I make an appointment?",
            "Do I need an appointment or can I walk in?",
            "Do you take walk-ins?",
            "Can I walk in without an appointment?",
            "How do I reschedule or cancel my appointment?",
            "Can I see a doctor today?",
        ],
        "keywords": ["appointment", "book", "booking", "schedule", "slot", "walkin", "reschedule", "cancel", "doctor", "visit", "today", "reserve"],
        "answer": (
            "You can book in three ways:\n\n"
            "1. Call or WhatsApp the reception during opening hours.\n"
            "2. Send us a message through this website.\n"
            "3. Walk in. We see walk-ins when there's space, but booked patients are seen first.\n\n"
            "To reschedule or cancel, please tell us at least 4 hours before your slot (sample policy)."
        ),
        "related": ["opening_hours", "what_to_bring"],
    },
    {
        "id": "services",
        "topic": "Services",
        "questions": [
            "What services do you offer?",
            "Do you have a dentist?",
            "Do you do lab tests?",
            "Do you offer vaccinations?",
            "Can children see a doctor at your clinic?",
        ],
        "keywords": ["services", "service", "offer", "treat", "treatment", "dentist", "dental", "lab", "test", "vaccine", "child", "paediatric", "maternity", "antenatal", "checkup", "consultation", "specialist"],
        "answer": (
            "Our sample services:\n\n"
            "- General consultations for adults and children\n"
            "- Vaccinations and health check-ups\n"
            "- Basic laboratory tests\n"
            "- Antenatal and family planning visits\n"
            "- Dental check-ups\n\n"
            "If you need a service that isn't listed, ask reception and we'll tell you where to go."
        ),
        "related": ["prices", "book_appointment"],
    },
    {
        "id": "prices",
        "topic": "Fees and payment",
        "questions": [
            "How much is a consultation?",
            "What are your fees?",
            "How can I pay?",
            "Do you take mobile money?",
            "Do you accept card payments?",
        ],
        "keywords": ["cost", "price", "fee", "fees", "pay", "payment", "cash", "momo", "mobile", "money", "card", "consultation", "bill", "invoice", "receipt"],
        "answer": (
            "A general consultation is RWF 15,000 (sample price). Lab tests, vaccinations and dental visits "
            "are priced separately, and reception can give you the price before you book.\n\n"
            "You can pay by cash, mobile money or card, and we give you a receipt."
        ),
        "related": ["insurance", "services"],
    },
    {
        "id": "insurance",
        "topic": "Insurance",
        "questions": [
            "Which insurance do you accept?",
            "Do you accept RAMA?",
            "Can I use my health insurance?",
            "Do you take international insurance?",
            "Do you direct bill insurers?",
        ],
        "keywords": ["insurance", "insured", "insurer", "rama", "rssb", "mutuelle", "mmi", "covered", "coverage", "claim", "claims", "direct", "billing"],
        "answer": (
            "In this sample we accept RAMA (RSSB), MMI, Radiant and several private and international insurers.\n\n"
            "Please bring your insurance card and ID. Some insurers need a referral or pay a share of the fee, "
            "so call reception before your visit to confirm your cover."
        ),
        "related": ["prices", "what_to_bring"],
    },
    {
        "id": "location",
        "topic": "Location and parking",
        "questions": [
            "Where is the clinic?",
            "What is your address?",
            "How do I get to the clinic?",
            "Is there parking?",
            "Are you near the city centre?",
        ],
        "keywords": ["where", "location", "located", "address", "directions", "map", "find", "parking", "near", "kacyiru", "kigali", "taxi", "moto", "bus"],
        "answer": (
            "Amahoro Family Clinic is in Kacyiru, Kigali, about 10 minutes from the city centre (sample address: KG 7 Ave, Kacyiru).\n\n"
            "There is free parking for patients, and moto and taxi drivers all know the way. "
            "The entrance is step-free for wheelchairs and prams."
        ),
        "related": ["opening_hours", "book_appointment"],
    },
    {
        "id": "emergency",
        "topic": "Emergencies",
        "questions": [
            "What do I do in an emergency?",
            "I need an ambulance",
            "This is urgent, who can I call?",
            "Do you have an emergency department?",
            "Someone has collapsed",
        ],
        "keywords": ["emergency", "emergencies", "urgent", "ambulance", "accident", "collapsed", "unconscious", "bleeding", "chest", "breathe", "breathing", "heart", "stroke", "poison", "serious", "severe", "hospital", "dying", "overdose"],
        "answer": (
            "If you or someone else may be in danger, don't wait for a reply here:\n\n"
            "- Call the emergency number (112 in Rwanda) now, or\n"
            "- Go straight to the nearest hospital.\n\n"
            "We're a family clinic, not an emergency hospital, and we can't treat emergencies or give advice over chat."
        ),
        "related": ["no_medical_advice", "location"],
    },
    {
        "id": "no_medical_advice",
        "topic": "Medical advice",
        "questions": [
            "I have a headache, what should I take?",
            "Can you diagnose my symptoms?",
            "What medicine should I take for a fever?",
            "Is my rash serious?",
            "Can the bot give medical advice?",
        ],
        "keywords": ["advice", "advise", "symptom", "symptoms", "diagnose", "diagnosis", "medicine", "medication", "drug", "pills", "dose", "dosage", "prescription", "pain", "fever", "headache", "cough", "rash", "sick", "ill", "treatment", "should"],
        "answer": (
            "I'm an FAQ assistant, and I can't give medical advice, diagnose symptoms or suggest medicines.\n\n"
            "For that, please book an appointment so a doctor can see you. "
            "If it's an emergency, call the emergency number (112 in Rwanda) or go to the nearest hospital."
        ),
        "related": ["book_appointment", "emergency"],
    },
    {
        "id": "what_to_bring",
        "topic": "What to bring",
        "questions": [
            "What should I bring to my appointment?",
            "Do I need ID?",
            "Which documents do I need for a first visit?",
            "Should I bring my previous medical records?",
        ],
        "keywords": ["bring", "documents", "document", "id", "passport", "card", "records", "previous", "first", "visit", "register", "registration", "referral"],
        "answer": (
            "Please bring:\n\n"
            "- An ID or passport\n"
            "- Your insurance card, if you have one\n"
            "- Any previous medical records, test results or a list of the medicines you take\n\n"
            "Arrive about 10 minutes early on your first visit so reception can register you."
        ),
        "related": ["insurance", "book_appointment"],
    },
    {
        "id": "languages",
        "topic": "Languages",
        "questions": [
            "Which languages do your doctors speak?",
            "Do you speak English?",
            "Is there someone who speaks French or Kinyarwanda?",
        ],
        "keywords": ["language", "languages", "english", "french", "kinyarwanda", "swahili", "speak", "interpreter", "translator"],
        "answer": "Our team speaks Kinyarwanda, English and French (sample). Tell reception your language when you book and we'll match you with a doctor who speaks it.",
        "related": ["book_appointment", "services"],
    },
    {
        "id": "talk_to_person",
        "topic": "Talk to reception",
        "questions": [
            "Can I talk to a person?",
            "I want to speak to the reception",
            "How do I contact the clinic?",
            "What is your phone number?",
        ],
        "keywords": ["person", "human", "reception", "receptionist", "contact", "phone", "call", "whatsapp", "email", "number", "staff", "speak"],
        "answer": (
            "Of course. Reception is open during our opening hours and can help with bookings, prices and insurance.\n\n"
            "In the live version this button opens the clinic's WhatsApp with your question already typed. "
            "This clinic is fictional, so nothing is sent."
        ),
        "related": ["opening_hours", "book_appointment"],
        "handoff": True,
    },
]

SMALL_TALK = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "muraho", "mwaramutse", "bonjour", "good morning", "good afternoon", "good evening", "hola"],
        "answer": (
            "Muraho! Welcome to Amahoro Family Clinic. I can answer questions about opening hours, "
            "appointments, services, insurance and where to find us. I can't give medical advice. "
            "What would you like to know?"
        ),
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "thx", "murakoze", "merci", "great thanks", "perfect", "awesome"],
        "answer": "Murakoze! Is there anything else I can help you with about the clinic?",
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "ciao", "murabeho"],
        "answer": "Murabeho! Take care.",
    },
}

STARTER_QUESTIONS = [
    "What are your opening hours?",
    "How do I book an appointment?",
    "Which insurance do you accept?",
    "What do I do in an emergency?",
]

# Words a patient may use -> the word this FAQ uses. (The clinic has its own
# vocabulary; it does not use the safari synonym list.)
SYNONYMS = {
    "hours": "hours", "opens": "hours", "open": "hours", "opening": "hours", "closes": "hours", "close": "hours", "closing": "hours", "closed": "hours",
    "appointments": "appointment", "booking": "appointment", "bookings": "appointment", "book": "appointment",
    "reserve": "appointment", "reservation": "appointment", "schedule": "appointment", "scheduled": "appointment",
    "reschedule": "appointment", "slot": "appointment", "slots": "appointment", "walkin": "appointment", "walk": "appointment", "walkins": "appointment",
    "cancel": "appointment", "cancellation": "appointment",
    "doctors": "doctor", "dr": "doctor", "physician": "doctor", "gp": "doctor",
    "service": "services", "offers": "services", "offer": "services", "offered": "services",
    "tests": "test", "testing": "test", "laboratory": "test", "lab": "test", "labs": "test", "bloodwork": "test",
    "vaccines": "vaccine", "vaccination": "vaccine", "vaccinations": "vaccine", "jab": "vaccine", "jabs": "vaccine", "shots": "vaccine",
    "kid": "child", "kids": "child", "children": "child", "baby": "child", "babies": "child", "paediatric": "child", "pediatric": "child",
    "dentist": "dental", "dentists": "dental", "teeth": "dental", "tooth": "dental",
    "pregnant": "antenatal", "pregnancy": "antenatal", "maternity": "antenatal",
    "price": "cost", "prices": "cost", "costs": "cost", "fee": "cost", "fees": "cost", "charge": "cost", "charges": "cost",
    "expensive": "cost", "cheap": "cost", "rate": "cost", "rates": "cost", "bill": "cost",
    "pay": "payment", "paying": "payment", "payments": "payment", "cash": "payment", "card": "payment", "cards": "payment",
    "momo": "payment", "mobile": "payment",
    "insured": "insurance", "insurer": "insurance", "insurers": "insurance", "insurances": "insurance", "covered": "insurance",
    "cover": "insurance", "coverage": "insurance", "rama": "insurance", "rssb": "insurance", "mutuelle": "insurance",
    "mmi": "insurance", "claim": "insurance", "claims": "insurance",
    "address": "location", "located": "location", "locations": "location", "directions": "location", "map": "location",
    "where": "location", "find": "location", "parking": "location", "park": "location", "near": "location",
    "emergencies": "emergency", "urgent": "emergency", "urgently": "emergency", "ambulance": "emergency", "accident": "emergency",
    "collapsed": "emergency", "unconscious": "emergency", "bleeding": "emergency", "stroke": "emergency",
    "poisoned": "emergency", "poison": "emergency", "overdose": "emergency", "dying": "emergency", "heart": "emergency",
    "chest": "emergency", "breathe": "emergency", "breathing": "emergency",
    "advise": "advice", "diagnose": "advice", "diagnosis": "advice", "diagnosed": "advice",
    "symptoms": "symptom", "medicines": "medicine", "medication": "medicine", "medications": "medicine", "meds": "medicine",
    "drug": "medicine", "drugs": "medicine", "pill": "medicine", "pills": "medicine", "tablet": "medicine", "tablets": "medicine",
    "dose": "medicine", "dosage": "medicine", "prescribe": "medicine", "prescription": "medicine",
    "headache": "pain", "fever": "pain", "cough": "pain", "rash": "pain", "ache": "pain", "hurts": "pain", "hurt": "pain",
    "sick": "pain", "ill": "pain", "illness": "pain",
    "passport": "documents", "document": "documents", "records": "documents", "record": "documents", "bring": "documents",
    "languages": "language", "english": "language", "french": "language", "kinyarwanda": "language", "swahili": "language",
    "interpreter": "language", "translator": "language",
    "human": "person", "reception": "person", "receptionist": "person", "staff": "person", "someone": "person",
    "phone": "contact", "call": "contact", "whatsapp": "contact", "email": "contact", "number": "contact",
}

# Wording that differs from the safari demo.
MESSAGES = {
    "empty_answer": "Type a question about the clinic and I'll do my best to help. I can't give medical advice.",
    "fallback_answer": (
        "I'm not sure I have the right answer to that, and I'd rather not guess. "
        "I can't give medical advice. " + EMERGENCY_NOTE + " Otherwise I can pass your question to reception, "
        "or you can pick one of these topics."
    ),
    "fallback_suggestions": ["How do I book an appointment?", "Can I talk to a person?"],
}
