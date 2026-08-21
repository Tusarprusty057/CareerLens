"""
CareerLens backend entrypoint.

FastAPI app wiring, CORS, health check, and feature routers.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import database_is_reachable
from app.routers.student import router as student_router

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

# Feature routers
app.include_router(student_router)


@app.get("/health")
def health() -> dict:
    """
    Liveness + MongoDB connectivity check.
    """
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "database": "connected" if database_is_reachable() else "disconnected",
    }


@app.get("/")
def root() -> dict:
    return {
        "message": f"{settings.APP_NAME} API — see /docs for available endpoints."
    }