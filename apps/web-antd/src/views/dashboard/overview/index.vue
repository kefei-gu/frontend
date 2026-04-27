<script lang="ts" setup>
import type { EchartsUIType } from '@vben/plugins/echarts';

import { onMounted, ref } from 'vue';

import { EchartsUI, useEcharts } from '@vben/plugins/echarts';
import { Card, Col, Row, Statistic } from 'ant-design-vue';

const growthChartRef = ref<EchartsUIType>();
const envChartRef = ref<EchartsUIType>();
const { renderEcharts: renderGrowthChart } = useEcharts(growthChartRef);
const { renderEcharts: renderEnvChart } = useEcharts(envChartRef);

// Mock KPI data
const kpiData = ref({
  predictedGrowth: 87,
  yieldScore: 92,
  healthScore: 95,
  daysToHarvest: 14,
});

onMounted(() => {
  // Growth trend line chart
  renderGrowthChart({
    title: { text: 'Plant Growth Trend (30 Days)', left: 'center' },
    tooltip: { trigger: 'axis' },
    legend: { data: ['Height (cm)', 'Leaf Count'], top: 30 },
    grid: { top: 60, left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: Array.from({ length: 30 }, (_, i) => `Day ${i + 1}`),
    },
    yAxis: [
      { type: 'value', name: 'Height (cm)' },
      { type: 'value', name: 'Leaf Count' },
    ],
    series: [
      {
        name: 'Height (cm)',
        type: 'line',
        smooth: true,
        areaStyle: { opacity: 0.15 },
        data: [
          2, 2.3, 2.8, 3.5, 4.2, 5.1, 6.0, 7.2, 8.5, 9.8, 11.2, 12.5, 14.0,
          15.3, 16.8, 18.0, 19.5, 20.8, 22.0, 23.5, 24.8, 26.0, 27.2, 28.5,
          29.5, 30.8, 31.8, 33.0, 34.0, 35.2,
        ],
      },
      {
        name: 'Leaf Count',
        type: 'line',
        smooth: true,
        yAxisIndex: 1,
        data: [
          2, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 8, 8, 9, 10, 10, 11, 12, 12,
          13, 14, 14, 15, 16, 16, 17, 18, 18, 19,
        ],
      },
    ],
  });

  // Environment gauge
  renderEnvChart({
    title: { text: 'Current Environment Status', left: 'center' },
    tooltip: { trigger: 'item' },
    series: [
      {
        name: 'pH',
        type: 'gauge',
        center: ['20%', '60%'],
        radius: '60%',
        min: 0,
        max: 14,
        detail: { formatter: '{value}', fontSize: 14 },
        data: [{ value: 6.2, name: 'pH' }],
        axisLine: {
          lineStyle: {
            width: 15,
            color: [
              [0.35, '#e74c3c'],
              [0.5, '#f39c12'],
              [0.65, '#2ecc71'],
              [0.78, '#f39c12'],
              [1, '#e74c3c'],
            ],
          },
        },
      },
      {
        name: 'EC',
        type: 'gauge',
        center: ['50%', '60%'],
        radius: '60%',
        min: 0,
        max: 5,
        detail: { formatter: '{value} mS/cm', fontSize: 14 },
        data: [{ value: 1.8, name: 'EC' }],
        axisLine: {
          lineStyle: {
            width: 15,
            color: [
              [0.2, '#f39c12'],
              [0.6, '#2ecc71'],
              [1, '#e74c3c'],
            ],
          },
        },
      },
      {
        name: 'Temp',
        type: 'gauge',
        center: ['80%', '60%'],
        radius: '60%',
        min: 10,
        max: 40,
        detail: { formatter: '{value}°C', fontSize: 14 },
        data: [{ value: 24, name: 'Water Temp' }],
        axisLine: {
          lineStyle: {
            width: 15,
            color: [
              [0.25, '#3498db'],
              [0.6, '#2ecc71'],
              [1, '#e74c3c'],
            ],
          },
        },
      },
    ],
  });
});
</script>

<template>
  <div class="p-5">
    <!-- KPI Cards -->
    <Row :gutter="16">
      <Col :span="6">
        <Card>
          <Statistic
            title="Predicted Growth Rate"
            :value="kpiData.predictedGrowth"
            suffix="%"
            :value-style="{ color: '#3f8600' }"
          />
        </Card>
      </Col>
      <Col :span="6">
        <Card>
          <Statistic
            title="Yield Score"
            :value="kpiData.yieldScore"
            suffix="/ 100"
            :value-style="{ color: '#1890ff' }"
          />
        </Card>
      </Col>
      <Col :span="6">
        <Card>
          <Statistic
            title="Health Score"
            :value="kpiData.healthScore"
            suffix="/ 100"
            :value-style="{ color: '#52c41a' }"
          />
        </Card>
      </Col>
      <Col :span="6">
        <Card>
          <Statistic
            title="Days to Harvest"
            :value="kpiData.daysToHarvest"
            suffix="days"
          />
        </Card>
      </Col>
    </Row>

    <!-- Growth Trend Chart -->
    <Card class="mt-4">
      <EchartsUI ref="growthChartRef" height="350px" />
    </Card>

    <!-- Environment Gauges -->
    <Card class="mt-4">
      <EchartsUI ref="envChartRef" height="300px" />
    </Card>
  </div>
</template>
