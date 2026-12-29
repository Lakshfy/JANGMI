"""Optional PostgreSQL connection management for JANGMI."""
import os
from functools import lru_cache

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


def database_url() -> str | None:
    """Return the configured URL without exposing it in API responses or logs."""
    return os.getenv("DATABASE_URL") or None


def database_configured() -> bool:
    return bool(database_url())


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    url = database_url()
    if not url:
        raise RuntimeError("DATABASE_URL is not configured")
    return create_engine(url, pool_pre_ping=True, pool_recycle=1800)


def check_database() -> bool:
    """Check connectivity with a minimal query."""
    with get_engine().connect() as connection:
        connection.execute(text("SELECT 1"))
    return True
