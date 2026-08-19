"""
Application configuration.

Loaded from environment variables (see .env.example). Never hardcode
secrets here — this file only defines *how* config is loaded.
"""
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # General
    APP_NAME: str = "CareerLens"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # Database — local PostgreSQL (installed directly on the machine, no Docker)
    DATABASE_URL: str = "postgresql+psycopg2://careerlens:careerlens@localhost:5432/careerlens"

    # Auth (config shape reserved for when the profile/auth phase adds it)
    SECRET_KEY: str = "change-me-in-env"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS — Next.js dev server
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]


@lru_cache
def get_settings() -> Settings:
    return Settings()
