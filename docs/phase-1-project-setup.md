# Phase 1 — Local Project Setup

## Scope

A working local web application: FastAPI backend + Next.js frontend
+ MongoDB, with nothing else. No Docker, no Android, no ML, no
feature logic (profile, careers, recommendations, roadmap, focus,
etc.) yet.

```
      Next.js  ──────►  FastAPI  ──────►  MongoDB
    (frontend/)         (backend/)     (career_lens db)
```

## Why MongoDB here (vs. the earlier PostgreSQL version)

This version of the spec deliberately uses MongoDB + PyMongo instead
of PostgreSQL + SQLAlchemy. Documents like a student profile (skills,
interests, preferences all nested under one student) map naturally
onto MongoDB's document model without needing five separate join
tables. Collections aren't created explicitly in this phase — MongoDB
creates a collection the first time a document is inserted into it,
which happens starting in Phase 3 (Data Pipeline) and Phase 5
(Student Profile).

## What exists after this phase

- `backend/` — FastAPI app with one real endpoint, `GET /health`,
  which checks live connectivity to MongoDB via the `ping` admin
  command.
- `frontend/` — Next.js app with one page that calls `/health` and
  displays live Backend/Database connection state.
- `backend/app/{models,schemas,routers,services,repositories,utils}`
  — empty package skeleton, ready for Phase 2 onward.
- `frontend/{app,components,hooks,lib,types,public}` — empty
  structure with one working example of each relevant piece.

## What does NOT exist yet (by design)

No auth, no student profile, no career/job/skill documents, no ML,
no Docker, no deployment. Those come in Phases 2–11 per the spec.
