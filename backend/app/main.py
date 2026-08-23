'''CareerLens application entrypoint for Phase 1.'''
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.config import get_settings
from app.database import database_is_reachable

settings = get_settings()
APP_DIRECTORY = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(APP_DIRECTORY / 'templates'))

app = FastAPI(
    title=settings.APP_NAME,
    description='Student Career Guidance, Job Search, and Job Market Analytics',
    version='0.1.0',
)
app.mount('/static', StaticFiles(directory=str(APP_DIRECTORY / 'static')), name='static')


@app.get('/', include_in_schema=False)
def home(request: Request):
    '''Render the Phase 1 CareerLens landing page.'''
    return templates.TemplateResponse(request, 'home.html', {'app_name': settings.APP_NAME})


@app.get('/health')
def health() -> dict[str, str]:
    '''Liveness endpoint with a real MongoDB connectivity check.'''
    return {
        'status': 'ok',
        'message': 'CareerLens backend is running',
        'database': 'connected' if database_is_reachable() else 'disconnected',
    }
