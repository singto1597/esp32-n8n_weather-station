import os
from typing import Optional
import asyncpg
from dotenv import load_dotenv

_pool: Optional[asyncpg.Pool] = None

load_dotenv()

def _get_dsn() -> str:
    """Build a PostgreSQL DSN from environment variables."""
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "postgres")
    database = os.getenv("DB_NAME", "weather")
    return f"postgresql://{user}:{password}@{host}:{port}/{database}"


async def init_pool() -> None:
    """Create the global asyncpg connection pool."""
    global _pool
    dsn = _get_dsn()
    _pool = await asyncpg.create_pool(dsn, min_size=2, max_size=10)


async def close_pool() -> None:
    """Close the global asyncpg connection pool."""
    global _pool
    if _pool:
        await _pool.close()
        _pool = None


async def get_pool() -> asyncpg.Pool:
    """FastAPI dependency: returns the global asyncpg Pool (must be initialised)."""
    assert _pool is not None, "Database pool not initialised – did you forget the lifespan?"
    return _pool
