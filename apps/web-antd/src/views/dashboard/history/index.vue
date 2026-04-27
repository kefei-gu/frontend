<script lang="ts" setup>
import type { EchartsUIType } from '@vben/plugins/echarts';

import { onMounted, ref } from 'vue';

import { EchartsUI, useEcharts } from '@vben/plugins/echarts';
import { Card, Col, Row, Table } from 'ant-design-vue';

const envChartRef = ref<EchartsUIType>();
const { renderEcharts } = useEcharts(envChartRef);

// Generate 30 days of mock history data
function generateHistory() {
  const records = [];
  const baseDate = new Date('2026-03-05');
  for (let i = 0; i < 30; i++) {
    const date = new Date(baseDate);
    date.setDate(date.getDate() + i);
    records.push({
      key: i,
      date: date.toISOString().split('T')[0],
      pH: Number((5.5 + Math.random() * 1.5).toFixed(1)),
      ec: Number((1.0 + Math.random() * 1.5).toFixed(1)),
      waterTemp: Number((20 + Math.random() * 6).toFixed(1)),
      airTemp: Number((22 + Math.random() * 6).toFixed(1)),
      humidity: Number((55 + Math.random() * 20).toFixed(0)),
      lightHours: Number((12 + Math.random() * 6).toFixed(0)),
      height: Number((2 + i * 1.1 + Math.random() * 0.5).toFixed(1)),
    });
  }
  return records;
}

const historyData = ref(generateHistory());

const columns = [
  { title: 'Date', dataIndex: 'date', key: 'date' },
  { title: 'pH', dataIndex: 'pH', key: 'pH' },
  { title: 'EC (mS/cm)', dataIndex: 'ec', key: 'ec' },
  { title: 'Water Temp (°C)', dataIndex: 'waterTemp', key: 'waterTemp' },
  { title: 'Air Temp (°C)', dataIndex: 'airTemp', key: 'airTemp' },
  { title: 'Humidity (%)', dataIndex: 'humidity', key: 'humidity' },
  { title: 'Light (h)', dataIndex: 'lightHours', key: 'lightHours' },
  { title: 'Height (cm)', dataIndex: 'height', key: 'height' },
];

onMounted(() => {
  const dates = historyData.value.map((r) => r.date);

  renderEcharts({
    title: { text: 'Environment History', left: 'center' },
    tooltip: { trigger: 'axis' },
    legend: {
      data: ['pH', 'EC', 'Water Temp', 'Humidity'],
      top: 30,
    },
    grid: {
      top: 60,
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
    xAxis: { type: 'category', data: dates },
    yAxis: [
      { type: 'value', name: 'pH / EC' },
      { type: 'value', name: 'Temp (°C) / Humidity (%)' },
    ],
    series: [
      {
        name: 'pH',
        type: 'line',
        smooth: true,
        data: historyData.value.map((r) => r.pH),
      },
      {
        name: 'EC',
        type: 'line',
        smooth: true,
        data: historyData.value.map((r) => r.ec),
      },
      {
        name: 'Water Temp',
        type: 'line',
        smooth: true,
        yAxisIndex: 1,
        data: historyData.value.map((r) => r.waterTemp),
      },
      {
        name: 'Humidity',
        type: 'line',
        smooth: true,
        yAxisIndex: 1,
        data: historyData.value.map((r) => r.humidity),
      },
    ],
  });
});
</script>

<template>
  <div class="p-5">
    <!-- Environment History Chart -->
    <Card>
      <EchartsUI ref="envChartRef" height="350px" />
    </Card>

    <!-- Data Table -->
    <Card class="mt-4" title="Daily Records">
      <Table
        :columns="columns"
        :data-source="historyData"
        :pagination="{ pageSize: 10 }"
        size="small"
        :scroll="{ x: 800 }"
      />
    </Card>
  </div>
</template>
