# CareerLens

See your career. Build your path. Find your future.

CareerLens is a student career guidance, job search, and job-market analytics web application.

## Phase 1

The active implementation is a single FastAPI application. It serves the Jinja2 homepage and static HTML, CSS, and JavaScript, and uses PyMongo to connect to the `career_lens` MongoDB database.

Included now:

- Homepage at `/`
- Static assets at `/static`
- Health endpoint at `/health`
- MongoDB configuration in `backend/.env.example`

The health response reports a real MongoDB connection status. With MongoDB running it returns status `ok`, message `CareerLens backend is running`, and database `connected`.

Profiles, recommendations, jobs, roadmaps, focus sessions, analytics, and machine learning are deferred to later phases.

## Run locally

```powershell
Copy-Item backend/.env.example backend/.env
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Set `MONGODB_URI` in `backend/.env` before starting the app. Then open `http://localhost:8000`.

The existing `frontend/` directory is retained but is not part of the active implementation; no separate React or Next.js frontend is required.
