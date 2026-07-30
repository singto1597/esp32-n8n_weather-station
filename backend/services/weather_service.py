from datetime import date, datetime
from typing import List, Optional
import asyncpg
from models.weather_schemas import WeatherLogResponse

async def get_current_weather(pool: asyncpg.Pool) -> Optional[WeatherLogResponse]:
    """Fetch the most recent weather log entry."""
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            """
            SELECT ts, site, temp, hum, aqi, heat_index, status_detail
            FROM weather_logs
            ORDER BY ts DESC
            LIMIT 1
            """
        )
        if row is None:
            return None
        return WeatherLogResponse(
            ts=row['ts'],
            site=row['site'],
            temp=float(row['temp']),
            hum=float(row['hum']),
            aqi=row['aqi'],
            heat_index=float(row['heat_index']),
            status_detail=row['status_detail']
        )

async def get_weather_history(
    pool: asyncpg.Pool,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None
) -> List[WeatherLogResponse]:
    """Fetch weather logs filtered by date range."""
    params: List = []
    where_conditions: List[str] = []
    idx = 1
    if start_date is not None:
        start_dt = datetime(start_date.year, start_date.month, start_date.day)
        where_conditions.append(f"ts >= ${idx}::timestamp")
        params.append(start_dt.isoformat())
        idx += 1
    if end_date is not None:
        end_dt = datetime(end_date.year, end_date.month, end_date.day, 23, 59, 59)
        where_conditions.append(f"ts <= ${idx}::timestamp")
        params.append(end_dt.isoformat())
        idx += 1
    where_clause = " AND ".join(where_conditions) if where_conditions else "TRUE"
    query = f"""
        SELECT ts, site, temp, hum, aqi, heat_index, status_detail
        FROM weather_logs
        WHERE {where_clause}
        ORDER BY ts DESC
        LIMIT 1000
    """
    async with pool.acquire() as conn:
        rows = await conn.fetch(query, *params)
        result: List[WeatherLogResponse] = []
        for row in rows:
            result.append(WeatherLogResponse(
                ts=row['ts'],
                site=row['site'],
                temp=float(row['temp']),
                hum=float(row['hum']),
                aqi=row['aqi'],
                heat_index=float(row['heat_index']),
                status_detail=row['status_detail']
            ))
        return result
