from datetime import datetime, date
from pydantic import BaseModel, Field
from typing import Optional

class WeatherLogResponse(BaseModel):
    ts: datetime
    station_id: str
    temp: Optional[float]
    hum: Optional[float]
    aqi: Optional[float]
    heat_index: Optional[float]
    status_detail: str

class WeatherHistoryQuery(BaseModel):
    start_date: Optional[date] = Field(default=None, description="Start date (inclusive)")
    end_date: Optional[date] = Field(default=None, description="End date (inclusive)")