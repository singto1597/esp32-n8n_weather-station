import api from './api'
import type { WeatherLog } from '../types/weather'

export async function getCurrentWeather(): Promise<WeatherLog> {
  // ยิง GET Request ไปที่ Backend 경로 /weather/current
  const response = await api.get('/weather/current')
  return response.data
}

export async function getWeatherHistory(
  startDate?: string,
  endDate?: string,
): Promise<WeatherLog[]> {
  // ยิง GET Request ไปที่ /weather/history พร้อมแนบ Date parameters (ถ้ามี)
  const response = await api.get('/weather/history', {
    params: {
      start_date: startDate,
      end_date: endDate
    }
  })
  return response.data
}