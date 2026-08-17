# CareerLens

> See your career. Build your path. Find your future.

CareerLens is a student career intelligence and job-market analytics
platform: career discovery, skill-gap analysis, personalized learning
roadmaps, job matching, and daily focus/streak tracking, built on
real job-market data.

**This repository is currently at Phase 0 — Foundation.** Only the
infrastructure skeleton exists: a working backend, web app, mobile app,
and database, all connected. Feature work (auth, careers, recommendations,
ML, etc.) is added incrementally in later phases — see
[`docs/architecture/phase-0-foundation.md`](docs/architecture/phase-0-foundation.md)
and the full project specification for the phase plan.

## Architecture (Phase 0)

```
                  CareerLens
                      │
        ┌─────────────┼─────────────┐
        ↓             ↓             ↓
      Web           Android       Backend
    (Next.js)      (Expo/RN)     (FastAPI)
        │             │             │
        └─────────────┼─────────────┘
                      ↓
                  PostgreSQL
```

## Tech stack

| Layer    | Stack                                              |
|----------|-----------------------------------------------------|
| Web      | Next.js, React, TypeScript, Tailwind CSS             |
| Mobile   | React Native, Expo, TypeScript                       |
| Backend  | Python, FastAPI, Pydantic, SQLAlchemy, Alembic       |
| Database | PostgreSQL                                           |
| Infra    | Docker, docker-compose                               |

## Prerequisites

- Python 3.11+
- Node.js 18+ and npm
- Docker + Docker Compose
- Expo Go app on your phone (or an Android emulator) for the mobile app

## 1. Clone & environment files

```bash
git clone <your-fork-url> CareerLens
cd CareerLens

cp backend/.env.example backend/.env
cp frontend/.env.local.example frontend/.env.local
```

## 2. Start PostgreSQL + backend (Docker)

```bash
docker compose up --build
```

This starts:
- `db` — PostgreSQL on `localhost:5432`
- `backend` — FastAPI on `localhost:8000`

Verify:

```bash
curl http://localhost:8000/health
# {"status":"ok","service":"CareerLens","database":"connected"}
```

### Running the backend without Docker (alternative)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Make sure Postgres is running and DATABASE_URL in .env points to it,
# then:
uvicorn app.main:app --reload
```

## 3. Start the web app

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

## 4. Start the mobile app

```bash
cd mobile
npm install
npx expo start
```

Scan the QR code with Expo Go (or press `a` for an Android emulator).

**Note:** Android emulators can't reach your machine via `localhost`.
The app defaults to `http://10.0.2.2:8000` for the emulator. On a
physical device, edit `apiBaseUrl` in `mobile/app.json` to your
computer's LAN IP (e.g. `http://192.168.1.23:8000`).

## Testing

```bash
cd backend
pytest
```

## Verification checklist (Phase 0 exit criteria)

- [ ] `docker compose up` starts `db` and `backend` with no errors
- [ ] `curl http://localhost:8000/health` returns `"database": "connected"`
- [ ] `npm run dev` in `frontend/` shows Backend: Connected, Database: Connected
- [ ] `npx expo start` in `mobile/` shows the same on a device/emulator
- [ ] `pytest` in `backend/` passes
- [ ] `git log` shows an initial commit

Once all boxes are checked, Phase 0 is complete and Phase 1 (Data
pipeline: ingesting the job-market dataset, ESCO/O*NET, and the first
Alembic migrations) begins.

## Project structure

```
CareerLens/
├── backend/       FastAPI app, tests, Dockerfile
├── frontend/      Next.js web app
├── mobile/        Expo/React Native app
├── ml/            ML pipeline (empty until Phase 9)
├── data/          raw / processed / external datasets (gitignored)
├── database/      schema docs, seed scripts, saved queries
├── docs/          architecture, API, and data documentation
├── tests/         cross-cutting/integration tests
└── docker-compose.yml
```

## Limitations (Phase 0)

- No authentication yet.
- No real career, skill, or job data yet — `/health` is the only
  meaningful endpoint.
- No ML components yet.

## Roadmap

See the full specification for Phases 1–10 (Data → Analytics → Career
Intelligence → Focus system → API → Web → Android → Advanced ML →
Deployment).
