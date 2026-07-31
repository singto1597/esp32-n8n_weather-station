import type { WeatherLog } from '../types/weather'

/**
 * Current (most recent) mock reading
 */
const mockCurrent: WeatherLog = {
  ts: new Date().toISOString(),
  station_id: 'STA-01',
  temp: 31.5,
  hum: 68,
  aqi: 45,
  heat_index: 35.2,
  status_detail: 'ปกติ',
}

/**
 * Generate a small history of recordings
 */
const generateMockHistory = (): WeatherLog[] => {
  const now = new Date()
  const records: WeatherLog[] = []
  for (let i = 12; i >= 0; i--) {
    const t = new Date(now.getTime() - i * 2 * 60 * 60 * 1000)
    records.push({
      ts: t.toISOString(),
      station_id: 'STA-01',
      temp: parseFloat((30 + Math.random() * 8).toFixed(1)),
      hum: Math.floor(60 + Math.random() * 30),
      aqi: Math.floor(30 + Math.random() * 60),
      heat_index: parseFloat((30 + Math.random() * 10).toFixed(1)),
      status_detail: 'ปกติ',
    })
  }
  return records
}

const mockHistory: WeatherLog[] = generateMockHistory()

export async function getCurrentWeather(): Promise<WeatherLog> {
  await new Promise((r) => setTimeout(r, 200))
  return { ...mockCurrent, ts: new Date().toISOString() }
}

export async function getWeatherHistory(
  _startDate?: string,
  _endDate?: string,
): Promise<WeatherLog[]> {
  await new Promise((r) => setTimeout(r, 300))
  if (Math.random() > 0.5) {
    return generateMockHistory()
  }
  return mockHistory
}