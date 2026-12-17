# Safari FAQ chatbot demo

A live demo of a website/WhatsApp FAQ chatbot for tour operators, built by
[Ashgan Mustafa](https://ashgan.tech).

The demo company, **Imisozi Safaris**, is fictional. Its prices and policies
are samples, not real offers.

## How it works

- `api/chat.py` is a Python serverless function (Vercel). `POST /api/chat`
  with `{"message": "..."}` returns the answer as JSON.
- `api/_engine.py` matches the question against the FAQ with TF-IDF and
  typo correction (Python standard library only, no paid AI key).
  When it isn't confident it says so and offers a hand-off to the team
  instead of guessing.
- `api/_faq_data.py` is the FAQ. For a real client, replace this file
  with their own questions and answers.
- `safari/` is the chat page: `index.html`, `styles.css`, `script.js` (no build step, no framework). The root `index.html` just redirects to `/safari/`.
- `apps-script/` holds the contact-form backend (Google Sheet); see `apps-script/README.md`.

## Run locally

```bash
python3 dev_server.py          # http://localhost:8000
python3 -m unittest tests.test_engine -v
```

## Deploy on Vercel

Import this repository in Vercel ("Add New… > Project"), keep the
framework preset as **Other**, and deploy. No environment variables needed.
