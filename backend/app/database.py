"""
MongoDB connection setup (PyMongo).

No collections are created here — that happens naturally in Phase 2
onward as documents get inserted (MongoDB creates collections
lazily), or explicitly via database/scripts/ if we want indexes set
up ahead of time. This module's only job right now is a real,
verifiable connection.
"""
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.errors import PyMongoError

from app.config import get_settings

settings = get_settings()

# serverSelectionTimeoutMS keeps failed connections from hanging the
# request for MongoDB's default 30s — we want a fast, clear failure.
client: MongoClient = MongoClient(
    settings.MONGODB_URI or 'mongodb://localhost:27017',
    serverSelectionTimeoutMS=3000,
)

db: Database = client[settings.MONGODB_DATABASE]


def get_db() -> Database:
    """FastAPI dependency that returns the shared database handle."""
    return db


def database_is_reachable() -> bool:
    """Used by /health to report real MongoDB connectivity."""
    try:
        client.admin.command("ping")
        return True
    except PyMongoError:
        return False
