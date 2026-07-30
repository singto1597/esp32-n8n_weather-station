import type { WeatherLog } from '../types/weather'

/**
 * Current (most recent) mock reading – a static object.
 */
const mockCurrent: WeatherLog = {
  ts: new Date().toISOString(),
  site: 'สถานีกลาง',
  temp: 31.5,
  hum: 68,
  aqi: 45,
  heat_index: 35.2,
  status_detail: 'ปานกลาง',
}

/**
 * Generate a small history of recordings spaced 2 hours apart.
 */
const generateMockHistory = (): WeatherLog[] => {
  const now = new Date()
  const records: WeatherLog[] = []
  for (let i = 12; i >= 0; i--) {
    const t = new Date(now.getTime() - i * 2 * 60 * 60 * 1000)
    records.push({
      ts: t.toISOString(),
      site: 'สถานีกลาง',
      temp: parseFloat((30 + Math.random() * 8).toFixed(1)),
      hum: Math.floor(60 + Math.random() * 30),
      aqi: Math.floor(30 + Math.random() * 60),
      heat_index: parseFloat((30 + Math.random() * 10).toFixed(1)),
      status_detail: 'ปานกลาง',
    })
  }
  return records
}

const mockHistory: WeatherLog[] = generateMockHistory()

/**
 * Simulate a successful API response for the current weather.
 * @returns a single WeatherLog object (the most recent entry)
 */
export async function getCurrentWeather(): Promise<WeatherLog> {
  // Simulate network latency (optional)
  await new Promise((r) => setTimeout(r, 200))
  return { ...mockCurrent, ts: new Date().toISOString() }
}

/**
 * Simulate fetching weather history.
 * Ignores date filters for now – always returns the full mockHistory.
 *
 * @returns list of WeatherLog objects ordered by timestamp descending
 */
export async function getWeatherHistory(
  _startDate?: string,
  _endDate?: string,
): Promise<WeatherLog[]> {
  await new Promise((r) => setTimeout(r, 300))
  // Return a fresh copy each time so the chart can show different random values
  if (Math.random() > 0.5) {
    return generateMockHistory()
  }
  return mockHistory
}
