# CareerLens (Web + MongoDB)

> See your career. Build your path. Find your future.

CareerLens is a student career intelligence and job-market analytics
web application: career discovery, skill-gap analysis, personalized
learning roadmaps, job matching, and daily focus/streak tracking,
built on real job-market data.

**This repository is currently at Phase 1 — Local Project Setup.**
Only the foundation exists: a working FastAPI backend, a working
Next.js frontend, and a MongoDB connection, all wired together.
Everything runs directly on your machine — **no Docker, no Android,
no cloud, no CI/CD** at this stage. Feature work (student profile,
career recommendations, skill gap, roadmap, focus system, job search,
ML) is added incrementally in later phases — see
[`docs/phase-1-project-setup.md`](docs/phase-1-project-setup.md) and
the full project specification for the phase plan.

## Architecture (Phase 1)

```
      Next.js  ──────►  FastAPI  ──────►  MongoDB
    (frontend/)         (backend/)     (career_lens db)
```

## Tech stack

| Layer    | Stack                                                  |
|----------|----------------------------------------------------------|
| Frontend | Next.js, React, TypeScript, Tailwind CSS, React Query    |
| Backend  | Python, FastAPI, Pydantic, PyMongo                        |
| Database | MongoDB (local install, or Atlas)                         |

No SQLAlchemy, no PostgreSQL — this version uses PyMongo directly
against MongoDB.

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm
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
4. Use that as `MONGODB_URI` in `backend/.env` (see below) — no other
   code changes needed.

## 1. Environment files

```bash
cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

(Windows PowerShell: use `copy` instead of `cp`.)

If you're using Atlas, edit `MONGODB_URI` in `backend/.env` to your
connection string. For a local install, the defaults already work.

## 2. Run the backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at http://localhost:8000. Interactive API docs at
http://localhost:8000/docs.

### Database connection test

```bash
curl http://localhost:8000/health
```

Expected:
```json
{"status":"ok","service":"CareerLens","database":"connected"}
```

If `database` shows `"disconnected"`, MongoDB either isn't running or
`MONGODB_URI` in `backend/.env` is wrong — recheck the steps above.

## 3. Run the frontend

In a **new terminal**:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000 — you should see:

```
CareerLens
See your career.
Build your path.
Find your future.

Backend: Connected
Database: Connected
```

## Testing

```bash
cd backend
source .venv/bin/activate
pytest
```

`test_database_connection` will skip (not fail) if MongoDB isn't
running yet — that's expected until you've started it.

## Verification checklist (Phase 1 exit criteria)

- [ ] MongoDB installed and running locally (or Atlas cluster reachable)
- [ ] `uvicorn app.main:app --reload` starts with no errors
- [ ] `curl http://localhost:8000/health` returns `"database": "connected"`
- [ ] `npm run dev` in `frontend/` shows Backend: Connected, Database: Connected
- [ ] `pytest` in `backend/` passes (no skips, once MongoDB is running)

Once every box is checked, Phase 1 is complete and Phase 2 (MongoDB
Connection — formalizing the `career_lens` database, first
collections, and connection hardening) begins per the spec's phase
order.

## Project structure

```
CareerLens/
├── backend/
│   ├── app/
│   │   ├── main.py         FastAPI app + /health
│   │   ├── config.py       Settings from .env
│   │   ├── database.py     PyMongo client/db handle
│   │   ├── models/         (empty — Phase 2+)
│   │   ├── schemas/        (empty — Phase 2+, Pydantic request/response models)
│   │   ├── routers/        (empty — Phase 2+)
│   │   ├── services/       (empty — Phase 2+, business logic)
│   │   ├── repositories/   (empty — Phase 2+, MongoDB query layer)
│   │   ├── utils/          (empty)
│   │   └── tests/          test_health.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── app/                 page.tsx, layout.tsx, globals.css
│   ├── components/common/   StatusRow.tsx
│   ├── hooks/                (empty — later phases)
│   ├── lib/                  api.ts
│   ├── types/                 health.ts
│   └── public/
├── data/            raw / processed / external datasets (gitignored)
├── ml/              ML pipeline + notebooks (empty until later phases)
├── database/        seed data, one-off scripts
├── docs/            architecture notes
└── tests/           cross-cutting/integration tests
```

## Limitations (Phase 1)

- No authentication yet.
- No real career, skill, or job data yet — `/health` is the only
  meaningful endpoint.
- No ML components yet.
- No Docker, Android, or deployment — intentionally out of scope for
  this version.

## Roadmap

See the full specification for Phases 2–11 (MongoDB Connection → Data
Pipeline → Job Market Analytics → Student Profile → Career
Intelligence → Job Intelligence → Focus System → Dashboard → ML →
Final Polish).
