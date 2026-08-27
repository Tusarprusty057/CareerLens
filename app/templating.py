"""
Shared Jinja2 templates instance.

Routers import `templates` from here (instead of instantiating their
own Jinja2Templates) so every route renders from the same templates/
directory and stays in sync if that path ever changes.
"""
from pathlib import Path

from fastapi.templating import Jinja2Templates

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
