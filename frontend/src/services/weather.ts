import api from './api'
import type { WeatherLog } from '../types/weather'

/**
 * Fetch weather history from the backend.
 * The backend limits to 1000 rows by default.
 */
export async function getWeatherHistory(
  startDate?: string,
  endDate?: string,
): Promise<WeatherLog[]> {
  const response = await api.get('/weather/history', {
    params: {
      start_date: startDate,
      end_date: endDate
    }
  })
  return response.data
}