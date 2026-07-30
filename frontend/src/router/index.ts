import { createRouter, createWebHistory, type RouteRecordRaw } from 'vue-router'
import DashboardWeather from '../views/DashboardWeather.vue'

const routes: Array<RouteRecordRaw> = [
  {
    path: '/weather',
    name: 'WeatherDashboard',
    component: DashboardWeather,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
