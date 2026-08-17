# Phase 0 — Foundation

## What exists after this phase

```
                  CareerLens
                      │
        ┌─────────────┼─────────────┐
        ↓             ↓             ↓
      Web           Android       Backend
        │             │             │
        └─────────────┼─────────────┘
                      ↓
                  PostgreSQL
```

- `backend/` — FastAPI app with a single real endpoint, `GET /health`,
  which also verifies live PostgreSQL connectivity.
- `frontend/` — Next.js app with one page that calls `/health` and
  displays connection state for Backend and Database.
- `mobile/` — Expo/React Native app with one screen that does the same
  health check.
- `docker-compose.yml` — spins up PostgreSQL and the backend together.

## What does NOT exist yet (by design)

No auth, no student profiles, no career data, no ML, no recommendations.
Those are Phases 1–9 in the main spec. Phase 0's only job is proving the
three apps and the database can all talk to each other reliably before
any feature work starts.

## Why this order

Building feature code (recommendations, roadmaps, focus sessions, etc.)
on top of an unverified stack means debugging two problems at once —
"is my feature wrong" and "is my infrastructure wrong." Phase 0 removes
the second question permanently.
