"""
CareerLens backend entrypoint.

Phase 1 scope ONLY: app wiring, CORS, and a /health endpoint that
proves the backend runs and can reach MongoDB. No feature routers
(student, careers, skills, roadmap, jobs, focus, progress) are wired
in yet — those are added in later phases, mounted under
app/routers/.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import database_is_reachable

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    description="Student Career Intelligence & Job Market Analytics Web App",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    """
    Liveness + MongoDB connectivity check, in one call.

    This is what the frontend polls to show "Backend: Connected /
    Database: Connected" on the home page, and what you curl manually
    to confirm MongoDB is reachable.
    """
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "database": "connected" if database_is_reachable() else "disconnected",
    }


@app.get("/")
def root() -> dict:
    return {"message": f"{settings.APP_NAME} API — see /docs for available endpoints."}
