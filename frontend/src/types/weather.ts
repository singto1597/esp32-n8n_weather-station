export interface WeatherLog {
  ts: string
  station_id: string
  temp: number | null
  hum: number | null
  aqi: number | null
  heat_index: number | null
  status_detail: string
}