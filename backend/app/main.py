"""
CareerLens backend entrypoint.

Phase 0 scope ONLY: app wiring, CORS, and a real health endpoint that
verifies database connectivity. All feature routers (auth, students,
careers, recommendations, ...) are added starting in later phases.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import database_is_reachable

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    description="Student Career Intelligence & Job Market Analytics Platform",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "database": "connected" if database_is_reachable() else "disconnected",
    }


@app.get("/")
def root() -> dict:
    return {"message": f"{settings.APP_NAME} API — see /docs for available endpoints."}
