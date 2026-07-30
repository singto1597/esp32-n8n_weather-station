export interface WeatherLog {
  ts: string           // ISO-8601 datetime string from backend
  site: string
  temp: number
  hum: number
  aqi: number
  heat_index: number
  status_detail: string
}
