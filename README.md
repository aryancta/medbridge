# MedBridge

> Turn confusing medical documents into plain-language answers in any language, with AI that cares.

<p align="center">
  <img src="frontend/public/hero.svg" width="620" alt="MedBridge — document becomes a clear, translated briefing" />
</p>

36% of US adults have low health literacy. Immigrants, elderly patients, and caregivers routinely receive lab results, discharge papers, and prescriptions full of jargon — often in a language that is not their first. That leads to missed medications, unasked questions, and worse outcomes.

MedBridge is our answer. Snap a photo or drop a PDF, and in under a minute you get a warm, multilingual briefing:

- **Plain-language summary** of what the document actually says, at a 6th-grade reading level.
- **Color-coded severity cards** for every key value (normal / borderline / urgent), with icons — accessible without color alone.
- **Glossary tooltips** on every underlined medical term.
- **5-7 personalized questions** to bring to your next doctor's visit.
- **Voice follow-up Q&A** in 8 languages, grounded in *your* document.
- **Caregiver share link** — a read-only, 4th-grade-level summary your family can open in one click.

Built at the Princeton AI Hackathon 2026.

## Quick demo (30 seconds)

1. `docker build -t medbridge . && docker run -p 3000:3000 -p 8000:8000 medbridge`
2. Open http://localhost:3000
3. Click **Translate a document** → pick **Español** → **Try a lab report**
4. Read the briefing, hover a term, open the share modal, tap the mic, ask *"¿Qué significa LDL alto?"*

No API key required — MedBridge ships with hand-crafted briefings for three sample documents across all eight supported languages, so the demo is flawless out of the box.

## Features

| Feature | Status |
|---|---|
| Document upload (JPG / PNG / PDF, up to 10 MB) | ✅ |
| OCR via Tesseract with graceful filename + sample fallback | ✅ |
| AI plain-language translation into 8 languages | ✅ |
| Color-coded severity highlighting with accessible icons | ✅ |
| Auto-generated "Questions to ask your doctor" + printable card | ✅ |
| Voice follow-up Q&A (Web Speech API STT + TTS) | ✅ |
| Caregiver share mode with read-only simplified view | ✅ |
| Document history persisted per browser session | ✅ |
| RTL support for Arabic | ✅ |
| Dual-mode LLM (OpenAI-compatible API or zero-key mock) | ✅ |

### Supported languages

English, Spanish, Mandarin, Hindi, Arabic, French, Tagalog, Vietnamese.

## Architecture

```
┌──────────────────────────────────┐      ┌──────────────────────────────────┐
│  Next.js 14 (App Router, TS)     │      │  FastAPI + SQLAlchemy + SQLite   │
│  - Tailwind + shadcn-style UI    │      │  - /api/upload   /api/analyze    │
│  - Framer Motion hero            │◀────▶│  - /api/briefing /api/qa         │
│  - Web Speech API (STT/TTS)      │      │  - /api/share    /api/history    │
│  - Rewrites /api/* → :8000       │      │  - services/llm.py (dual mode)   │
└──────────────────────────────────┘      │  - services/mock_data.py (8 langs)│
                                          │  - services/ocr.py (pytesseract) │
                                          └──────────────────────────────────┘
```

- `backend/services/llm.py` picks real or mock inference per request. If `OPENAI_API_KEY` is set, it calls a Chat Completions endpoint with `response_format=json_object` and a strict schema. Otherwise it matches the document to one of three hand-crafted samples.
- `backend/services/mock_data.py` is ~1,400 lines of hand-written, clinician-informed content: a lab report, a discharge summary, and a prescription, each translated and re-voiced across all eight languages with language-specific reading-level tags.
- Data persists in `/data/medbridge.db` (SQLite) inside the container, mounted to a named Docker volume.

## Tech stack

**Frontend:** Next.js 14, TypeScript, Tailwind CSS, Radix UI primitives (dialog / tooltip / tabs), Framer Motion, Lucide icons, Web Speech API.
**Backend:** FastAPI, SQLAlchemy 2, SQLite, Pydantic v2, httpx, pypdf, pytesseract (optional).
**Packaging:** Docker multi-stage (Node 20 build → Python 3.12 runtime with Node co-installed), supervised from a single `start.sh`.

## Local development

### Prerequisites
- Node.js 20+
- Python 3.11+
- (Optional) `tesseract-ocr` on your PATH for richer OCR on uploaded photos.

### Backend
```bash
cd backend
pip install -r requirements.txt
MEDBRIDGE_DATA_DIR=./data uvicorn backend.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev      # http://localhost:3000
```

The Next dev server proxies `/api/*` to `http://localhost:8000`.

### Using a real LLM (optional)

Set any OpenAI-compatible endpoint:

```bash
export OPENAI_API_KEY=sk-...
export OPENAI_BASE_URL=https://api.openai.com/v1   # optional
export OPENAI_MODEL=gpt-4o-mini                    # optional
```

If the call fails for any reason, MedBridge silently falls back to mock data — the demo never breaks.

## Docker

One image, both services:

```bash
docker build -t medbridge .
docker run --rm -p 3000:3000 -p 8000:8000 medbridge
# or
docker compose up --build
```

## API (at a glance)

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/api/health` | Liveness check |
| `GET` | `/api/samples` | List built-in demo documents |
| `POST` | `/api/samples/{id}/load` | Seed a sample document into the DB |
| `POST` | `/api/upload` | Upload file → OCR → document row |
| `POST` | `/api/analyze` | Generate (or fetch cached) briefing for a doc + language |
| `GET` | `/api/briefing/{id}` | Full briefing object |
| `POST` | `/api/qa` | Follow-up Q&A grounded on a briefing |
| `POST` | `/api/share` | Create a caregiver share link |
| `GET` | `/api/share/{token}` | Read caregiver summary |
| `GET` | `/api/history` | Past briefings for this session |

## A note on safety

MedBridge explains documents — it does not give medical advice, diagnose, or prescribe. Every page carries that reminder. The AI is grounded in the user's uploaded document; out-of-scope questions trigger a gentle "ask your doctor" fallback.

## Credits

- **Aryan Choudhary** — design, frontend, backend, content writing
- Fonts: Inter + Lora
- Icons: Lucide
- Built at the **Princeton AI Hackathon 2026**
