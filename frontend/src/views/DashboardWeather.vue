<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import Swal from 'sweetalert2'
import type { WeatherLog } from '../types/weather'
import { getCurrentWeather, getWeatherHistory } from '../services/weather'
import ApexChart from 'vue3-apexcharts'

// ---------- state ----------
const isLoading = ref(true)
const currentWeather = ref<WeatherLog | null>(null)
const historyData = ref<WeatherLog[]>([])

// ---------- data loading ----------
async function loadData() {
  isLoading.value = true
  try {
    const [current, history] = await Promise.all([
      getCurrentWeather(),
      getWeatherHistory(),
    ])
    currentWeather.value = current
    historyData.value = history
  } catch (error: unknown) {
    let message = 'ไม่สามารถโหลดข้อมูลสภาพอากาศได้'
    if (error instanceof Error) {
      message = error.message
    }
    await Swal.fire({
      icon: 'error',
      title: 'เกิดข้อผิดพลาด',
      text: message,
    })
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  loadData()
})

// ---------- chart data (vue3-apexcharts) ----------
const chartOptions = computed(() => {
  if (historyData.value.length === 0) {
    return {
      series: [
        { name: 'อุณหภูมิ (°C)', data: [] as number[] },
        { name: 'ความชื้น (%)', data: [] as number[] },
      ],
      chart: { type: 'line' as const, height: 350 },
      xaxis: { categories: [] as string[] },
      stroke: { curve: 'smooth' as const },
      colors: ['#f97316', '#06b6d4'],
    }
  }
  const times = historyData.value.map((r) => {
    const d = new Date(r.ts)
    return d.toLocaleTimeString('th-TH', { hour: '2-digit', minute: '2-digit' })
  })
  return {
    series: [
      {
        name: 'อุณหภูมิ (°C)',
        data: historyData.value.map((r) => r.temp),
      },
      {
        name: 'ความชื้น (%)',
        data: historyData.value.map((r) => r.hum),
      },
    ],
    chart: { type: 'line' as const, height: 350 },
    xaxis: { categories: times },
    stroke: { curve: 'smooth' as const },
    colors: ['#f97316', '#06b6d4'],
  }
})
</script>

<template>
  <div class="mx-auto max-w-7xl p-4">
    <!-- Loading spinner -->
    <div v-if="isLoading" class="flex items-center justify-center py-20">
      <span class="loading loading-spinner loading-lg text-primary"></span>
    </div>

    <!-- Main content -->
    <div v-else>
      <!-- Current weather cards -->
      <div v-if="currentWeather" class="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center">
            <h2 class="card-title">อุณหภูมิ</h2>
            <p class="text-3xl font-bold">{{ currentWeather.temp }}°C</p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center">
            <h2 class="card-title">ความชื้น</h2>
            <p class="text-3xl font-bold">{{ currentWeather.hum }}%</p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center">
            <h2 class="card-title">AQI</h2>
            <p class="text-3xl font-bold">{{ currentWeather.aqi }}</p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center">
            <h2 class="card-title">สถานะ</h2>
            <p class="text-xl font-medium">{{ currentWeather.status_detail }}</p>
          </div>
        </div>
      </div>

      <!-- Chart -->
      <div v-if="historyData.length > 0" class="card bg-base-100 shadow-xl">
        <div class="card-body">
          <h2 class="card-title mb-4">ประวัติอุณหภูมิและความชื้น</h2>
          <ApexChart
            :options="chartOptions"
            :series="chartOptions.series"
            type="line"
            height="350"
          />
        </div>
      </div>

      <!-- No data placeholder -->
      <div v-if="!currentWeather && historyData.length === 0" class="py-20 text-center text-base-content/60">
        ยังไม่มีข้อมูลสภาพอากาศ
      </div>
    </div>
  </div>
</template>

<style scoped>
/* minimal scope – only to ensure loading spinner is visible */
</style>
