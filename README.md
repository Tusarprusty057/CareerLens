# CareerLens (Web)

> See your career. Build your path. Find your future.

CareerLens is a student career intelligence and job-market analytics
web application: career discovery, skill-gap analysis, personalized
learning roadmaps, job matching, and daily focus/streak tracking,
built on real job-market data.

**This repository is currently at Phase 1 — Project Setup.** Only the
foundation exists: a working backend, a working frontend, and a
locally-installed PostgreSQL database, all connected. Everything runs
directly on your machine — **no Docker, no Android, no cloud, no
CI/CD** at this stage. Feature work (student profile, career
recommendations, skill gap, roadmap, focus system, job search, ML) is
added incrementally in later phases — see
[`docs/phase-1-project-setup.md`](docs/phase-1-project-setup.md) and
the full project specification for the phase plan.

## Architecture (Phase 1)

```
      Next.js  ──────►  FastAPI  ──────►  PostgreSQL
    (frontend/)         (backend/)      (installed locally)
```

## Tech stack

| Layer    | Stack                                                |
|----------|-------------------------------------------------------|
| Frontend | Next.js, React, TypeScript, Tailwind CSS, React Query |
| Backend  | Python, FastAPI, Pydantic, SQLAlchemy                 |
| Database | PostgreSQL (local install)                            |

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- PostgreSQL 14+ installed locally

### Installing PostgreSQL locally

**macOS (Homebrew):**
```bash
brew install postgresql@16
brew services start postgresql@16
```

**Windows:**
Download and run the installer from https://www.postgresql.org/download/windows/
(this also installs `psql` and pgAdmin). Make sure the PostgreSQL
service is running after install.

**Linux (Debian/Ubuntu):**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

### Create the database and user

Open `psql` as the postgres superuser and run:

```sql
CREATE USER careerlens WITH PASSWORD 'careerlens';
CREATE DATABASE careerlens OWNER careerlens;
```

On macOS/Linux you can usually do this in one line:
```bash
psql postgres -c "CREATE USER careerlens WITH PASSWORD 'careerlens';"
psql postgres -c "CREATE DATABASE careerlens OWNER careerlens;"
```

On Windows, open the **SQL Shell (psql)** from the Start Menu and run
the two `CREATE` statements above.

## 1. Environment files

```bash
cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

(Windows PowerShell: use `copy` instead of `cp`.)

If you used a different username/password/database name above, update
`DATABASE_URL` in `backend/.env` to match.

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

If `database` shows `"disconnected"`, PostgreSQL either isn't running
or `DATABASE_URL` in `backend/.env` doesn't match how you created the
database — recheck the steps above.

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
Backend: Connected
Database: Connected
```

## Testing

```bash
cd backend
source .venv/bin/activate
pytest
```

`test_database_connection` will skip (not fail) if PostgreSQL isn't
running yet — that's expected until you've completed the database
setup above.

## Verification checklist (Phase 1 exit criteria)

- [ ] PostgreSQL installed and running locally
- [ ] `careerlens` user and database created
- [ ] `uvicorn app.main:app --reload` starts with no errors
- [ ] `curl http://localhost:8000/health` returns `"database": "connected"`
- [ ] `npm run dev` in `frontend/` shows Backend: Connected, Database: Connected
- [ ] `pytest` in `backend/` passes (no skips, once Postgres is running)

Once every box is checked, Phase 1 is complete and Phase 2 (Database —
real tables, relationships, and seed data) begins.

## Project structure

```
CareerLens/
├── backend/
│   └── app/
│       ├── main.py        FastAPI app + /health
│       ├── config.py      Settings from .env
│       ├── database.py    SQLAlchemy engine/session
│       ├── models/        (empty — Phase 2)
│       ├── schemas/       (empty — Phase 2+)
│       ├── routers/       (empty — Phase 2+)
│       ├── services/      (empty — Phase 2+)
│       ├── utils/         (empty)
│       └── tests/         test_health.py
├── frontend/
│   ├── app/                page.tsx, layout.tsx, globals.css
│   ├── components/common/  StatusRow.tsx
│   ├── lib/                api.ts
│   ├── hooks/               (empty — later phases)
│   └── types/               health.ts
├── data/            raw / processed / external datasets (gitignored)
├── ml/              ML pipeline (empty until Phase 9)
├── database/        schema docs, saved queries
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

See the full specification for Phases 2–10 (Database → Data Pipeline
→ Analytics → Career Intelligence → Job Intelligence → Focus System →
Main Dashboard → ML → Polish).
