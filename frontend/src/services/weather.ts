// 🧪  Mock data fallback – real API calls are bypassed until the backend is ready.
import {
  getCurrentWeather as mockGetCurrent,
  getWeatherHistory as mockGetHistory,
} from './weather-mock'
import type { WeatherLog } from '../types/weather'

/**
 * Fetch the current weather reading from the mock source.
 * @returns a single WeatherLog object (the most recent entry)
 */
export async function getCurrentWeather(): Promise<WeatherLog> {
  return mockGetCurrent()
}

/**
 * Fetch weather history from the mock source.
 * Date filters are currently ignored so the chart always has dummy data.
 *
 * @returns list of WeatherLog objects ordered by timestamp descending
 */
export async function getWeatherHistory(
  _startDate?: string,
  _endDate?: string,
): Promise<WeatherLog[]> {
  return mockGetHistory()
}
