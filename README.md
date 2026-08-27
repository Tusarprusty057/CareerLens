# CareerLens

> See your career. Build your path. Find your future.

CareerLens is a student career guidance, job search, and job-market
analytics web application: career discovery, skill-gap analysis,
personalized learning roadmaps, job matching, and daily focus/streak
tracking, built on real job-market data.

**This repository is currently at Phase 1 — Project Setup.** Only the
foundation exists: a working FastAPI backend, a server-rendered
HTML/CSS/JS frontend (Jinja2 templates, no React/Next.js/TypeScript),
and a MongoDB connection, all wired together. Everything runs
directly on your machine — **no Docker, no cloud, no CI/CD** at this
stage. Feature work (student profile, career recommendations, skill
gap, roadmap, focus system, job search, ML) is added incrementally in
later phases.

## Architecture (Phase 1)

```
   HTML / CSS / JavaScript
            │
            ▼
     Jinja2 Templates
            │
            ▼
        FastAPI
        Python
            │
            ▼
   MongoDB (career_lens db)
```

## Tech stack

| Layer         | Stack                                              |
|---------------|-----------------------------------------------------|
| Frontend      | HTML, CSS, JavaScript, Jinja2 (served by FastAPI)   |
| Backend       | Python, FastAPI, Pydantic                           |
| Database      | MongoDB, via PyMongo                                |
| Data science  | Pandas, NumPy, Scikit-learn (from Phase 2 onward)   |

No React, no Next.js, no TypeScript, no SQLAlchemy, no PostgreSQL, no
Docker — this version is deliberately simplified to one Python web
app plus a document database.

## Prerequisites

- Python 3.11+
- MongoDB 6+ (local install), **or** a free MongoDB Atlas cluster

### Option A — Local MongoDB install

**macOS (Homebrew):**
```bash
brew tap mongodb/brew
brew install mongodb-community@7.0
brew services start mongodb-community@7.0
```

**Windows:**
Download the installer from https://www.mongodb.com/try/download/community
and run it (choose "Install as a Service" so it starts automatically).

**Linux (Debian/Ubuntu):**
```bash
sudo apt update
sudo apt install -y mongodb
sudo systemctl start mongodb
# If your distro only ships mongodb-org via MongoDB's own apt repo,
# follow: https://www.mongodb.com/docs/manual/administration/install-on-linux/
```

No database or collections need to be created manually — connecting
with the right `MONGODB_DATABASE` name is enough; MongoDB creates the
database and collections lazily the first time data is written.

### Option B — MongoDB Atlas (no local install)

1. Create a free cluster at https://www.mongodb.com/cloud/atlas
2. Add your IP to the cluster's network access list
3. Create a database user and copy the connection string (starts with
   `mongodb+srv://`)
4. Use that as `MONGODB_URI` in `.env` (see below) — no code changes
   needed.

## 1. Environment file

```bash
cp .env.example .env
```

(Windows PowerShell: use `copy` instead of `cp`.)

If you're using Atlas, edit `MONGODB_URI` in `.env` to your connection
string. For a local install, the defaults already work.

## 2. Install & run

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- Homepage: http://localhost:8000
- Interactive API docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### Health check

```bash
curl http://localhost:8000/health
```

Expected:
```json
{"status":"ok","message":"CareerLens backend is running","database":"connected"}
```

If `database` shows `"disconnected"`, MongoDB either isn't running or
`MONGODB_URI` in `.env` is wrong — recheck the steps above. The
homepage's status panel reflects the same check live in the browser.

## Testing

```bash
source .venv/bin/activate
pytest
```

`test_database_connection` will skip (not fail) if MongoDB isn't
running yet — that's expected until you've started it.

## Verification checklist (Phase 1 exit criteria)

- [ ] MongoDB installed and running locally (or Atlas cluster reachable)
- [ ] `uvicorn app.main:app --reload` starts with no errors
- [ ] `curl http://localhost:8000/health` returns `"database": "connected"`
- [ ] Homepage at `/` shows Backend: Online, Database: Online
- [ ] `pytest` passes (no skips, once MongoDB is running)

Once every box is checked, Phase 1 is complete and Phase 2 (Dataset &
Data Analytics — loading a real job dataset, cleaning it with Pandas,
and storing the result in MongoDB) begins.

## Project structure

```
CareerLens/
├── app/
│   ├── main.py            FastAPI app, static mount, routers
│   ├── database.py        PyMongo client/db handle
│   ├── config.py          Settings from .env
│   ├── templating.py      Shared Jinja2Templates instance
│   ├── routers/
│   │   ├── home.py        GET / (homepage), GET /health
│   │   └── student.py     POST /students/ (early Phase 4 scaffold)
│   ├── services/          (empty — Phase 5+, business logic)
│   ├── models/            student.py
│   ├── schemas/           student.py (Pydantic request models)
│   ├── repositories/      student_repository.py (MongoDB query layer)
│   ├── utils/             (empty)
│   ├── templates/         base.html, home.html
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/main.js
│   └── tests/             test_health.py
├── data/
│   ├── raw/                (gitignored — Phase 2 datasets go here)
│   └── processed/           (gitignored)
├── scripts/                clean_jobs.py, analyze_jobs.py, load_to_mongodb.py (Phase 2)
├── notebooks/               exploration & analysis notebooks (Phase 2+)
├── requirements.txt
├── .env / .env.example
└── .gitignore
```

## What's already there beyond Phase 1

`app/models/student.py`, `app/schemas/student.py`,
`app/repositories/student_repository.py`, and `app/routers/student.py`
were carried over from earlier work: a working `POST /students/`
endpoint that writes a student document to MongoDB. It isn't part of
the Phase 1 checklist above and hasn't been touched — it's flagged
here so it's clear what's new in this pass versus what already
existed. It will likely be renamed to `profile.py` and built out
properly in Phase 4 (Student Profile).

## Limitations (Phase 1)

- No real career, skill, or job data yet — `/health` and the
  `/students/` scaffold are the only meaningful endpoints.
- No career recommendations, skill-gap analysis, roadmap, job search,
  or focus timer yet.
- No ML components yet.
- No Docker, or deployment — intentionally out of scope for this
  version.

## Roadmap

See the full specification for Phases 2–10 (Dataset & Data Analytics →
Analytics Dashboard → Student Profile → Career Recommendation → Skill
Gap & Roadmap → Job Search & Matching → Focus & Productivity → Final
Dashboard → Optional Scikit-learn Improvements).
