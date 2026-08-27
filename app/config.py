"""
Application configuration.
"""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    APP_NAME: str = "CareerLens"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    MONGODB_URI: str = "mongodb://localhost:27017"
    MONGODB_DATABASE: str = "career_lens"

    SESSION_SECRET: str = "change-this-development-secret"


@lru_cache
def get_settings() -> Settings:
    return Settings()
