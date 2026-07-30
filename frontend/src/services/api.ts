import axios from 'axios'

/**
 * VITE_API_BASE_URL must be set at build time (via .env or docker‑compose).
 * Defaults to '/api' so it works both in development and in the container (with nginx proxy).
 * Avoid hard‑coding the full URL because the exact hostname differs between Docker and local dev.
 */
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? '/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

export default api
