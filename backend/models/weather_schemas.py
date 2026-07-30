from datetime import datetime, date
from pydantic import BaseModel, Field
from typing import Optional

class WeatherLogResponse(BaseModel):
    ts: datetime
    site: str
    temp: float
    hum: float
    aqi: int
    heat_index: float
    status_detail: str

class WeatherHistoryQuery(BaseModel):
    start_date: Optional[date] = Field(default=None, description="Start date (inclusive)")
    end_date: Optional[date] = Field(default=None, description="End date (inclusive)")
