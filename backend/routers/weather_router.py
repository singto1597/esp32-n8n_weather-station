from datetime import date
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
import asyncpg
from models.weather_schemas import WeatherLogResponse
from services.weather_service import get_current_weather, get_weather_history
from core.database import get_pool  # adjust import path to your existing dependency

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/current", response_model=WeatherLogResponse)
async def current_weather(pool: asyncpg.Pool = Depends(get_pool)):
    weather = await get_current_weather(pool)
    if weather is None:
        raise HTTPException(status_code=404, detail="No weather data available")
    return weather

@router.get("/history", response_model=List[WeatherLogResponse])
async def weather_history(
    start_date: Optional[date] = Query(None, description="Start date (YYYY-MM-DD)"),
    end_date: Optional[date] = Query(None, description="End date (YYYY-MM-DD)"),
    pool: asyncpg.Pool = Depends(get_pool)
):
    logs = await get_weather_history(pool, start_date, end_date)
    return logs
