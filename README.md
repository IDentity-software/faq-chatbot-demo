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
- `safari/`, `clinic/`, `ngo/` and `hotels/` are the demo chat pages (each: `index.html`, `styles.css`, `script.js`; no build step, no framework). The root `index.html` is the landing page that links to them.
- One backend serves all demos. `api/_faq_data.py` (safari), `api/_clinic_data.py`, `api/_ngo_data.py` and `api/_hotels_data.py` hold each FAQ; a page picks its FAQ by sending `"bot": "clinic"` (`"ngo"`, `"hotels"`) to `/api/chat`, and `safari` is the default. To add a category, add a data module and register it in `DATASETS` in `api/chat.py`.
- `apps-script/` holds the contact-form backend (Google Sheet); see `apps-script/README.md`.

## Run locally

```bash
python3 dev_server.py          # http://localhost:8000
python3 -m unittest tests.test_engine -v
```

## Deploy on Vercel

Import this repository in Vercel ("Add New… > Project"), keep the
framework preset as **Other**, and deploy. No environment variables needed.
