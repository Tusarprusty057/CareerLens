# Phase 1: Project Setup

Phase 1 uses one FastAPI application to serve the homepage and API. Jinja2 templates and static assets are served from `backend/app`; MongoDB is accessed through PyMongo using the `career_lens` database.

## Included

- Jinja2 homepage at `/`
- Static assets at `/static`
- MongoDB-aware health endpoint at `/health`

## Not included

- Separate React or Next.js frontend
- Profiles, careers, jobs, roadmaps, focus, analytics, or ML features

Install dependencies from `backend/requirements.txt`, configure `backend/.env`, start MongoDB, and run `uvicorn app.main:app --reload` from `backend`.
