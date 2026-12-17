"""Sample FAQ for "Isoko Community Trust", a fictional Kigali non-profit.

Everything here is demo content. Programmes, figures, bank/MoMo details and
contact details are samples, not a real appeal. A real NGO's FAQ replaces
this file.

Same entry format as _faq_data.py (id, topic, questions, keywords, answer,
related). This bot answers only from these entries; anything it is unsure
about goes to the team instead of a guess.
"""

COMPANY = {
    "name": "Isoko Community Trust",
    "tagline": "Education and livelihoods in Rwanda",
    "is_fictional": True,
}

FAQ = [
    {
        "id": "about_mission",
        "topic": "About us",
        "questions": [
            "What does your organisation do?",
            "What is your mission?",
            "Tell me about the trust",
            "When were you founded?",
        ],
        "keywords": ["about", "mission", "who", "founded", "history", "organisation", "organization", "ngo", "charity", "trust", "vision", "work"],
        "answer": (
            "Isoko Community Trust is a sample Rwandan non-profit. We help children stay in school "
            "and help families build steady incomes, working with local schools and village cooperatives.\n\n"
            "We are fictional, so the details here are examples of what a real NGO's FAQ could say."
        ),
        "related": ["programmes", "where_money_goes"],
    },
    {
        "id": "programmes",
        "topic": "Our programmes",
        "questions": [
            "What programmes do you run?",
            "What projects do you have?",
            "Where do you work?",
            "Who do you help?",
            "What are your areas of work?",
        ],
        "keywords": ["programme", "programmes", "program", "projects", "project", "work", "areas", "beneficiaries", "help", "district", "schools", "livelihoods", "impact"],
        "answer": (
            "We run three sample programmes:\n\n"
            "- School Support: uniforms, books and meals so children can stay in class\n"
            "- Girls in Learning: mentoring and scholarships for secondary school\n"
            "- Family Livelihoods: savings groups, farming training and small-business grants\n\n"
            "We work in sample districts around Kigali, Rulindo and Nyamagabe."
        ),
        "related": ["sponsor_child", "donate"],
    },
    {
        "id": "donate",
        "topic": "How to donate",
        "questions": [
            "How can I donate?",
            "Can I give a monthly donation?",
            "Do you accept mobile money?",
            "Can I donate from abroad?",
            "How do I make a one-off gift?",
            "Can I pay by card?",
        ],
        "keywords": ["donate", "donation", "give", "giving", "gift", "monthly", "momo", "mobile", "card", "bank", "transfer", "paypal", "abroad", "support", "contribute", "recurring"],
        "answer": (
            "Thank you for thinking of giving! You can donate in three sample ways:\n\n"
            "1. Mobile money (MTN MoMo or Airtel Money) from within Rwanda\n"
            "2. Card or bank transfer from anywhere in the world\n"
            "3. A monthly gift, which helps us plan ahead and can be changed or stopped any time\n\n"
            "Every amount helps. In the live version this answer would link to your donation page."
        ),
        "related": ["where_money_goes", "tax_receipt"],
    },
    {
        "id": "where_money_goes",
        "topic": "Where your money goes",
        "questions": [
            "Where does my money go?",
            "How much goes to administration?",
            "How do you spend donations?",
            "Are you transparent about your finances?",
            "Can I see your annual report?",
            "Is my donation used for the programmes?",
        ],
        "keywords": ["money", "spend", "spent", "funds", "administration", "overheads", "percent", "transparent", "transparency", "accounts", "audit", "audited", "annual", "report", "finances", "accountable"],
        "answer": (
            "In our sample figures, 85% of every donation goes straight to programmes, "
            "10% to fundraising and 5% to running the office.\n\n"
            "We publish an audited annual report every year, so you can see exactly how funds were used. "
            "You can also ask us to restrict your gift to one programme."
        ),
        "related": ["donate", "tax_receipt"],
    },
    {
        "id": "tax_receipt",
        "topic": "Receipts and tax",
        "questions": [
            "Will I get a receipt?",
            "Is my donation tax deductible?",
            "Can I get a donation certificate?",
            "Do you give receipts for tax?",
        ],
        "keywords": ["receipt", "receipts", "tax", "deductible", "certificate", "invoice", "proof", "refund", "cancel", "deduction"],
        "answer": (
            "Yes, every donation gets an emailed receipt within a few days. Receipts include our "
            "registration details so you can use them for your records.\n\n"
            "Tax rules differ by country, so please check with your own tax adviser whether a gift can be deducted."
        ),
        "related": ["donate", "where_money_goes"],
    },
    {
        "id": "volunteer",
        "topic": "Volunteering",
        "questions": [
            "Can I volunteer?",
            "How do I become a volunteer?",
            "Do you take international volunteers?",
            "Can I volunteer for just a week?",
            "What skills do you need?",
        ],
        "keywords": ["volunteer", "volunteers", "volunteering", "help", "skills", "week", "weeks", "months", "international", "students", "join", "team"],
        "answer": (
            "We'd love your help. Sample volunteer options:\n\n"
            "- Local volunteers: a few hours a week at partner schools or events\n"
            "- Skilled volunteers: teaching, accounting, design or IT for 1 to 6 months\n"
            "- Visiting volunteers: short placements of at least 4 weeks\n\n"
            "Tell us about yourself through this website and our volunteer coordinator will reply."
        ),
        "related": ["jobs_internships", "visit_us"],
    },
    {
        "id": "sponsor_child",
        "topic": "Sponsoring a child",
        "questions": [
            "How does child sponsorship work?",
            "Can I sponsor a child?",
            "How much does it cost to sponsor a student?",
            "Will I hear from the child I sponsor?",
            "Can I fund a scholarship?",
        ],
        "keywords": ["sponsor", "sponsorship", "sponsoring", "child", "student", "scholarship", "school", "fees", "education", "girl", "letters", "updates"],
        "answer": (
            "Sponsorship covers a child's school fees, uniform, books and meals for a year. "
            "A sample sponsorship is 150,000 RWF a year (about 12,500 RWF a month).\n\n"
            "Sponsors get a yearly progress update and a card from the student. For child safety we never "
            "share photos or addresses, and we don't arrange private visits."
        ),
        "related": ["programmes", "donate"],
    },
    {
        "id": "corporate_partner",
        "topic": "Partnerships and companies",
        "questions": [
            "Can my company partner with you?",
            "Do you work with businesses?",
            "How can we sponsor an event?",
            "Do you accept corporate donations?",
            "Can we match our staff's donations?",
        ],
        "keywords": ["company", "companies", "corporate", "business", "businesses", "partner", "partnership", "sponsor", "csr", "employees", "staff", "matching", "event", "foundation", "grant"],
        "answer": (
            "Yes, we work with companies and foundations. Sample ways to partner:\n\n"
            "- Sponsor a programme or a school for a year\n"
            "- Staff giving and donation matching\n"
            "- Skills partnerships, such as free design, legal or IT help\n\n"
            "Our partnerships lead will send you a short proposal and impact report."
        ),
        "related": ["where_money_goes", "talk_to_person"],
    },
    {
        "id": "in_kind",
        "topic": "Donating items",
        "questions": [
            "Can I donate books or clothes?",
            "Do you accept items?",
            "Can I donate a laptop?",
            "Where can I drop off donations?",
            "Do you take second-hand goods?",
        ],
        "keywords": ["items", "goods", "books", "clothes", "laptop", "laptops", "computers", "uniforms", "supplies", "drop", "dropoff", "secondhand", "inkind", "stationery"],
        "answer": (
            "Yes, we accept some items. Most useful: school books, stationery, school uniforms and working laptops.\n\n"
            "Please check with us before you bring anything so we can match it to a real need. "
            "We can't take used clothing, food or medicines."
        ),
        "related": ["visit_us", "donate"],
    },
    {
        "id": "visit_us",
        "topic": "Visiting and location",
        "questions": [
            "Where is your office?",
            "Can I visit a project?",
            "What are your office hours?",
            "How do I find you?",
            "Can I come and see your work?",
        ],
        "keywords": ["office", "visit", "visits", "address", "location", "hours", "open", "where", "find", "directions", "tour", "field", "map"],
        "answer": (
            "Our sample office is in Kacyiru, Kigali, open Monday to Friday, 08:00 to 17:00.\n\n"
            "Project visits can be arranged for supporters and partners with a week's notice. "
            "We schedule them with the schools and families' consent, so we can't promise same-day visits."
        ),
        "related": ["volunteer", "talk_to_person"],
    },
    {
        "id": "jobs_internships",
        "topic": "Jobs and internships",
        "questions": [
            "Are you hiring?",
            "Do you have any job openings?",
            "Do you offer internships?",
            "How do I apply to work for you?",
            "Where do I send my CV?",
        ],
        "keywords": ["job", "jobs", "hiring", "vacancy", "vacancies", "career", "careers", "internship", "internships", "intern", "apply", "cv", "resume", "employment", "recruit"],
        "answer": (
            "Open roles and internships are posted on our website, and we reply to every application. "
            "We prefer applicants with local experience and Kinyarwanda, English or French.\n\n"
            "No role open right now? You can still send a short note about yourself and we'll keep it on file."
        ),
        "related": ["volunteer", "talk_to_person"],
    },
    {
        "id": "safeguarding",
        "topic": "Reporting a concern",
        "questions": [
            "How do I report a concern?",
            "Who do I contact about child safety?",
            "I want to report misconduct",
            "How can I raise a complaint?",
            "Do you have a safeguarding policy?",
        ],
        "keywords": ["report", "concern", "complaint", "complain", "safeguarding", "safety", "abuse", "misconduct", "fraud", "whistleblow", "policy", "protection", "confidential"],
        "answer": (
            "We take every concern seriously. You can report a safeguarding concern, a complaint or suspected misconduct "
            "to our safeguarding officer in confidence, and anonymously if you prefer. Our safeguarding policy is public.\n\n"
            "If a child is in immediate danger, please contact the police or local authorities first."
        ),
        "related": ["talk_to_person"],
        "handoff": True,
    },
    {
        "id": "media_press",
        "topic": "Media and fundraising events",
        "questions": [
            "I'm a journalist, who do I contact?",
            "Can I run a fundraiser for you?",
            "Can I raise money for the trust?",
            "Can I use your logo?",
            "Do you do talks at schools?",
        ],
        "keywords": ["journalist", "press", "media", "interview", "fundraiser", "fundraising", "raise", "marathon", "event", "logo", "talk", "speaker", "story"],
        "answer": (
            "For media requests and interviews, our communications officer is the right person.\n\n"
            "Want to fundraise for us, for example by running a race or hosting a dinner? Wonderful. "
            "We can send a fundraising pack, and please ask us before using our name or logo."
        ),
        "related": ["donate", "talk_to_person"],
    },
    {
        "id": "talk_to_person",
        "topic": "Talk to the team",
        "questions": [
            "Can I talk to a person?",
            "I want to speak to someone",
            "How do I contact you?",
            "What is your phone number?",
            "What is your email address?",
        ],
        "keywords": ["person", "human", "team", "contact", "phone", "call", "whatsapp", "email", "number", "staff", "speak", "someone"],
        "answer": (
            "Of course. Our team replies on weekdays and can help with donations, volunteering and partnerships.\n\n"
            "In the live version this button opens the NGO's WhatsApp with your question already typed. "
            "This NGO is fictional, so nothing is sent."
        ),
        "related": ["donate", "volunteer"],
        "handoff": True,
    },
]

SMALL_TALK = {
    "greeting": {
        "patterns": ["hi", "hello", "hey", "muraho", "mwaramutse", "bonjour", "good morning", "good afternoon", "good evening", "hola"],
        "answer": (
            "Muraho! Welcome to Isoko Community Trust. I can answer questions about donating, volunteering, "
            "our programmes, sponsorship and partnerships. What would you like to know?"
        ),
    },
    "thanks": {
        "patterns": ["thanks", "thank you", "thx", "murakoze", "merci", "great thanks", "perfect", "awesome"],
        "answer": "Murakoze cyane! Thank you for caring. Is there anything else I can help you with?",
    },
    "bye": {
        "patterns": ["bye", "goodbye", "see you", "ciao", "murabeho"],
        "answer": "Murabeho! Thank you for your interest in our work.",
    },
}

STARTER_QUESTIONS = [
    "How can I donate?",
    "Where does my money go?",
    "Can I volunteer?",
    "How does child sponsorship work?",
]

# Words a supporter may use -> the word this FAQ uses.
SYNONYMS = {
    "donating": "donate", "donated": "donate", "donations": "donation", "donor": "donate", "donors": "donate",
    "contribute": "donate", "contribution": "donation", "contributions": "donation", "pledge": "donate", "gift": "donation", "gifts": "donation",
    "giving": "donate", "give": "donate", "fund": "donate", "funding": "donate",
    "monthly": "recurring", "regular": "recurring", "subscription": "recurring", "standing": "recurring",
    "momo": "mobile", "airtel": "mobile", "mtn": "mobile", "paypal": "card", "visa": "card", "mastercard": "card", "wire": "bank", "swift": "bank",
    "volunteers": "volunteer", "volunteering": "volunteer", "volunteered": "volunteer", "intern": "internship", "interns": "internship",
    "internships": "internship", "jobs": "job", "hiring": "job", "vacancy": "job", "vacancies": "job", "career": "job", "careers": "job",
    "recruiting": "job", "employment": "job", "apply": "job", "application": "job",
    "sponsorship": "sponsor", "sponsoring": "sponsor", "sponsored": "sponsor", "adopt": "sponsor", "godparent": "sponsor",
    "scholarships": "scholarship", "pupil": "student", "pupils": "student", "students": "student", "kid": "child", "kids": "child", "children": "child",
    "orphan": "child", "orphans": "child",
    "spent": "spend", "spending": "spend", "funds": "money", "cash": "money", "overhead": "administration", "overheads": "administration",
    "admin": "administration", "percentage": "percent", "transparent": "transparency", "accountable": "transparency", "accountability": "transparency",
    "audited": "audit", "audits": "audit", "financial": "finances", "accounts": "finances", "budget": "finances",
    "receipts": "receipt", "deductible": "tax", "taxes": "tax", "certificate": "receipt", "invoice": "receipt",
    "companies": "company", "corporate": "company", "business": "company", "businesses": "company", "firm": "company", "employer": "company",
    "partners": "partner", "partnering": "partner", "partnership": "partner", "partnerships": "partner", "csr": "company", "collaborate": "partner",
    "item": "items", "goods": "items", "clothes": "items", "clothing": "items", "book": "books", "laptops": "laptop", "computer": "laptop", "computers": "laptop",
    "address": "office", "located": "office", "location": "office", "headquarters": "office", "hq": "office", "directions": "office",
    "visiting": "visit", "visitors": "visit", "tour": "visit", "projects": "project", "programmes": "programme", "programs": "programme", "program": "programme",
    "concerns": "concern", "complain": "complaint", "complaints": "complaint", "abuse": "concern", "misconduct": "concern", "fraud": "concern",
    "whistleblower": "concern", "whistleblowing": "concern", "safeguard": "safeguarding", "protect": "safeguarding", "protection": "safeguarding",
    "journalist": "press", "reporter": "press", "newspaper": "press", "interview": "press", "fundraise": "fundraiser", "fundraising": "fundraiser",
    "human": "person", "someone": "person", "staff": "person", "phone": "contact", "call": "contact", "whatsapp": "contact", "email": "contact", "number": "contact",
}

# Wording that differs from the safari demo.
MESSAGES = {
    "empty_answer": "Type a question about the trust and I'll do my best to help.",
    "fallback_answer": (
        "I'm not sure I have the right answer to that, and I'd rather not guess. "
        "I can pass your question to our team, or you can pick one of these topics."
    ),
    "fallback_suggestions": ["How can I donate?", "Can I talk to a person?"],
}
