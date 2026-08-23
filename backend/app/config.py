'''Application configuration loaded from the local environment.'''
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    '''Runtime settings. Copy .env.example to .env to configure MongoDB.'''

    model_config = SettingsConfigDict(env_file='.env', extra='ignore')
    APP_NAME: str = 'CareerLens'
    MONGODB_URI: str = 'mongodb://localhost:27017'
    MONGODB_DATABASE: str = 'career_lens'


@lru_cache
def get_settings() -> Settings:
    return Settings()
