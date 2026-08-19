# Phase 1 — Project Setup

## Scope

This phase establishes a working local web application: FastAPI
backend + Next.js frontend + a locally-installed PostgreSQL database,
with nothing else. No Docker, no Android, no ML, no feature logic
(profile, careers, recommendations, roadmap, focus, etc.) yet.

```
      Next.js  ──────►  FastAPI  ──────►  PostgreSQL
    (frontend/)         (backend/)      (installed locally)
```

## What exists after this phase

- `backend/` — FastAPI app with one real endpoint, `GET /health`,
  which checks live connectivity to a local PostgreSQL database.
- `frontend/` — Next.js app with one page that calls `/health` and
  displays live Backend/Database connection state.
- `backend/app/{models,schemas,routers,services,utils}` — empty
  package skeleton, ready for Phase 2 onward.
- `frontend/{app,components,lib,hooks,types}` — empty structure with
  one working example of each (a page, a component, the api client,
  and a type file).

## What does NOT exist yet (by design)

No auth, no student profile, no career/job/skill data, no ML, no
Docker, no deployment. Those come in Phases 2–10 per the main spec.

## Why no Docker here

The spec for this version deliberately keeps everything local: a
Docker layer adds a debugging surface (networking, volumes, image
rebuilds) that isn't needed to prove the app itself works. PostgreSQL
installed directly on the machine is simpler to reason about while
the core product is still being built.
