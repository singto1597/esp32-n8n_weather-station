import api from '@/services/api'
import type { AxiosResponse } from 'axios'
import type { WeatherLog } from '@/types/weather'

/**
 * Fetch the current weather reading.
 * @returns a single WeatherLog object (the most recent entry)
 */
export async function getCurrentWeather(): Promise<WeatherLog> {
  const response: AxiosResponse<WeatherLog> = await api.get('/weather/current')
  return response.data
}

/**
 * Fetch weather history, optionally filtered by date range.
 * Backend expects `start_date` and `end_date` query params in YYYY-MM-DD format.
 *
 * @param startDate  inclusive start date (ISO string)
 * @param endDate    inclusive end date (ISO string)
 * @returns list of WeatherLog objects ordered by timestamp descending
 */
export async function getWeatherHistory(
  startDate?: string,
  endDate?: string,
): Promise<WeatherLog[]> {
  const params: Record<string, string> = {}
  if (startDate) params.start_date = startDate
  if (endDate) params.end_date = endDate
  const response: AxiosResponse<WeatherLog[]> = await api.get('/weather/history', { params })
  return response.data
}
