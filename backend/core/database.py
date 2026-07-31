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

'''
-- 2. สร้างตารางเก็บข้อมูลดิบ (เพิ่ม aqi และ heat_index)
CREATE TABLE weather_logs (
    ts TIMESTAMP NOT NULL,
    site TEXT NOT NULL,
    temp NUMERIC,
    hum NUMERIC,
    aqi NUMERIC,             -- อนุญาตให้เป็น NULL ได้ เผื่อ API ของ IQAir ล่ม
    heat_index NUMERIC,      -- อนุญาตให้เป็น NULL ได้
    status_detail TEXT NOT NULL
);

-- สร้าง Index เพื่อให้ดึงข้อมูลย้อนหลังและทำกราฟได้เร็วๆ
CREATE INDEX idx_weather_logs_ts ON weather_logs(ts DESC);

-- 3. สร้างตารางเก็บข้อมูลสรุปรายวัน (รองรับค่าเฉลี่ย AQI และ Heat Index สูงสุด)
CREATE TABLE daily_summaries (
    summary_date DATE NOT NULL,
    site TEXT NOT NULL,
    total_rows INTEGER,
    temp_min NUMERIC,
    temp_avg NUMERIC,
    temp_max NUMERIC,
    hum_min NUMERIC,
    hum_avg NUMERIC,
    hum_max NUMERIC,
    aqi_avg NUMERIC,         -- เก็บค่าฝุ่นเฉลี่ยของวันนั้น
    heat_index_max NUMERIC,  -- เก็บดัชนีความร้อนสูงสุดที่เจอในวันนั้น
    count_high INTEGER,
    count_low INTEGER,
    count_recovery INTEGER,
    count_normal INTEGER,
    PRIMARY KEY (summary_date, site)
);
'''