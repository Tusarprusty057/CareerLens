"""
Homepage and health-check routes.

This is the one router Phase 1 needs: a rendered homepage (Jinja2 +
HTML/CSS/JS, no React/Next.js) and a /health endpoint that reports
real — not faked — MongoDB connectivity.
"""
from fastapi import APIRouter, Request

from app.config import get_settings
from app.database import database_is_reachable
from app.templating import templates

router = APIRouter(tags=["Home"])
settings = get_settings()


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"app_name": settings.APP_NAME},
    )


@router.get("/health")
def health() -> dict:
    """
    Liveness + MongoDB connectivity check.

    Response shape is intentionally exact — the frontend's status
    panel and the Phase 1 exit-criteria checklist both depend on it:
    {"status": "ok", "message": "...", "database": "connected"|"disconnected"}
    """
    return {
        "status": "ok",
        "message": f"{settings.APP_NAME} backend is running",
        "database": "connected" if database_is_reachable() else "disconnected",
    }
