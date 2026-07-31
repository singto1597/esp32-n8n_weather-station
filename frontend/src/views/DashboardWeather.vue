<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import Swal from 'sweetalert2'
import type { WeatherLog } from '../types/weather'
import { getWeatherHistory } from '../services/weather'
import ApexChart from 'vue3-apexcharts'

// ---------- State ----------
const isLoading = ref(true)
const rawHistoryData = ref<WeatherLog[]>([]) // เก็บข้อมูลดิบทั้งหมดที่ดึงมา
const selectedStation = ref<string>('')      // เก็บชื่อสถานีที่เลือกใน Dropdown

// ---------- Data Loading ----------
async function loadData() {
  isLoading.value = true
  try {
    // ดึงแค่ History อย่างเดียว เพราะมันมาหมดแล้ว
    const history = await getWeatherHistory()
    rawHistoryData.value = history
    
    // ถ้ายิงมาแล้วมีข้อมูล และยังไม่ได้เลือกสถานี ให้ Auto-select สถานีแรกที่เจอ
    if (history.length > 0 && !selectedStation.value) {
      selectedStation.value = availableStations.value[0]
    }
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

// ---------- Computed Properties (หัวใจหลักของการกรองข้อมูล) ----------

// 1. สกัดชื่อสถานีทั้งหมดที่มีใน Data (ไม่เอาซ้ำ) เพื่อสร้าง Dropdown
const availableStations = computed(() => {
  const stations = rawHistoryData.value.map(log => log.station_id)
  return [...new Set(stations)].sort() // ใช้ Set กรองตัวซ้ำ และ sort เรียงตามตัวอักษร
})

// 2. กรองข้อมูล History ให้เหลือเฉพาะของสถานีที่เลือก
const filteredHistory = computed(() => {
  if (!selectedStation.value) return []
  return rawHistoryData.value.filter(log => log.station_id === selectedStation.value)
})

// 3. ดึงข้อมูลสภาพอากาศล่าสุดของสถานีที่เลือก (คือ Array ช่องแรกสุดของสถานีนั้น)
const currentStationWeather = computed(() => {
  if (filteredHistory.value.length === 0) return null
  return filteredHistory.value[0]
})

// ---------- Chart Data (vue3-apexcharts) ----------
const chartOptions = computed(() => {
  if (filteredHistory.value.length === 0) {
    return {
      series: [],
      chart: { type: 'line' as const, height: 350 },
      xaxis: { categories: [] as string[] },
      stroke: { curve: 'smooth' as const },
      colors: ['#f97316', '#06b6d4', '#ef4444'],
    }
  }
  
  // เรียงเวลากลับหลัง (จากเก่าไปใหม่) เพื่อให้กราฟวิ่งจากซ้ายไปขวา
  const chartData = [...filteredHistory.value].reverse()

  const times = chartData.map((r) => {
    const d = new Date(r.ts)
    return d.toLocaleTimeString('th-TH', { hour: '2-digit', minute: '2-digit' })
  })

  return {
    series: [
      {
        name: 'อุณหภูมิ (°C)',
        data: chartData.map((r) => r.temp !== null ? r.temp : null),
      },
      {
        name: 'ความชื้น (%)',
        data: chartData.map((r) => r.hum !== null ? r.hum : null),
      },
      {
        name: 'ดัชนีความร้อน (°C)',
        data: chartData.map((r) => r.heat_index !== null ? r.heat_index : null),
      }
    ],
    chart: { type: 'line' as const, height: 350 },
    xaxis: { categories: times, tickAmount: 10 },
    stroke: { curve: 'smooth' as const, width: 2 },
    colors: ['#f97316', '#06b6d4', '#ef4444'],
    dataLabels: { enabled: false }
  }
})
</script>

<template>
  <div class="mx-auto max-w-7xl p-4">
    
    <!-- Header & Dropdown -->
    <div class="flex flex-col sm:flex-row justify-between items-center mb-6">
      <h1 class="text-2xl font-bold mb-4 sm:mb-0">ระบบติดตามสภาพอากาศ</h1>
      
      <!-- Dropdown เลือกสถานี -->
      <div v-if="availableStations.length > 0" class="flex items-center gap-2">
        <label for="stationSelect" class="font-medium">เลือกสถานี:</label>
        <select 
          id="stationSelect"
          v-model="selectedStation" 
          class="select select-bordered select-sm w-full max-w-xs"
        >
          <option v-for="station in availableStations" :key="station" :value="station">
            {{ station }}
          </option>
        </select>
      </div>
    </div>

    <!-- Loading spinner -->
    <div v-if="isLoading" class="flex items-center justify-center py-20">
      <span class="loading loading-spinner loading-lg text-primary"></span>
    </div>

    <!-- Main content -->
    <div v-else>
      <!-- Current weather cards -->
      <div v-if="currentStationWeather" class="mb-6 grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-5">
        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center p-4">
            <h2 class="card-title text-sm text-gray-500">อุณหภูมิ</h2>
            <p class="text-2xl font-bold text-orange-500">
              {{ currentStationWeather.temp !== null ? currentStationWeather.temp + '°C' : 'N/A' }}
            </p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center p-4">
            <h2 class="card-title text-sm text-gray-500">ความชื้น</h2>
            <p class="text-2xl font-bold text-cyan-500">
              {{ currentStationWeather.hum !== null ? currentStationWeather.hum + '%' : 'N/A' }}
            </p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center p-4">
            <h2 class="card-title text-sm text-gray-500">ดัชนีความร้อน</h2>
            <p class="text-2xl font-bold text-red-500">
              {{ currentStationWeather.heat_index !== null ? currentStationWeather.heat_index + '°C' : 'N/A' }}
            </p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center p-4">
            <h2 class="card-title text-sm text-gray-500">AQI</h2>
            <p class="text-2xl font-bold text-purple-500">
              {{ currentStationWeather.aqi !== null ? currentStationWeather.aqi : 'N/A' }}
            </p>
          </div>
        </div>

        <div class="card bg-base-100 shadow-xl">
          <div class="card-body items-center text-center p-4">
            <h2 class="card-title text-sm text-gray-500">สถานะ</h2>
            <p class="text-lg font-medium text-gray-700">
              {{ currentStationWeather.status_detail }}
            </p>
          </div>
        </div>
      </div>

      <!-- Chart -->
      <div v-if="filteredHistory.length > 0" class="card bg-base-100 shadow-xl">
        <div class="card-body">
          <h2 class="card-title mb-4">ประวัติข้อมูล: {{ selectedStation }}</h2>
          <ApexChart
            :options="chartOptions"
            :series="chartOptions.series"
            type="line"
            height="350"
          />
        </div>
      </div>

      <!-- No data placeholder -->
      <div v-if="!currentStationWeather && filteredHistory.length === 0" class="py-20 text-center text-base-content/60">
        ไม่พบข้อมูลของสถานีนี้
      </div>
    </div>
  </div>
</template>