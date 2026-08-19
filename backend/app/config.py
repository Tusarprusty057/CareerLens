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

    # MongoDB — local install by default; swap MONGODB_URI for an
    # Atlas connection string (mongodb+srv://...) with no code changes.
    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DATABASE: str = "career_lens"

    # Auth (config shape reserved for the profile/auth phase)
    SECRET_KEY: str = "change-me-in-env"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # CORS — Next.js dev server
    FRONTEND_URL: str = "http://localhost:3000"


@lru_cache
def get_settings() -> Settings:
    return Settings()
