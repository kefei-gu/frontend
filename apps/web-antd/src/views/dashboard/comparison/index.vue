<script lang="ts" setup>
import type { EchartsUIType } from '@vben/plugins/echarts';

import { onMounted, ref } from 'vue';

import { EchartsUI, useEcharts } from '@vben/plugins/echarts';
import { Button, Card, Col, Descriptions, Row, Tag } from 'ant-design-vue';

const barChartRef = ref<EchartsUIType>();
const lineChartRef = ref<EchartsUIType>();
const { renderEcharts: renderBar } = useEcharts(barChartRef);
const { renderEcharts: renderLine } = useEcharts(lineChartRef);

// Scenario definitions
const baseline = {
  name: 'Baseline',
  lightHours: 12,
  pH: 6.5,
  ec: 1.2,
  waterTemp: 20,
  humidity: 60,
};

const optimised = {
  name: 'AI Optimised',
  lightHours: 16,
  pH: 6.0,
  ec: 1.8,
  waterTemp: 23,
  humidity: 65,
};

function simulateGrowth(config: typeof baseline) {
  const phFactor = 1 - Math.abs(config.pH - 6.0) * 0.15;
  const ecFactor = 1 - Math.abs(config.ec - 1.5) * 0.1;
  const lightFactor = Math.min(config.lightHours / 16, 1.2);
  const tempFactor = 1 - Math.abs(config.waterTemp - 22) * 0.03;
  const humFactor = 1 - Math.abs(config.humidity - 65) * 0.005;
  const rate = 0.8 * phFactor * ecFactor * lightFactor * tempFactor * humFactor;
  const data: number[] = [];
  let h = 2;
  for (let i = 0; i < 30; i++) {
    h += rate * (1 + Math.sin(i / 5) * 0.1);
    data.push(Number(h.toFixed(1)));
  }
  return data;
}

const baselineData = simulateGrowth(baseline);
const optimisedData = simulateGrowth(optimised);
const days = Array.from({ length: 30 }, (_, i) => `Day ${i + 1}`);

const improvement = ref(
  Math.round(
    (((optimisedData.at(-1) ?? 0) - (baselineData.at(-1) ?? 0)) /
      (baselineData.at(-1) ?? 1)) *
      100,
  ),
);

onMounted(() => {
  renderLine({
    title: { text: 'Growth Curve Comparison', left: 'center' },
    tooltip: { trigger: 'axis' },
    legend: { data: ['Baseline', 'AI Optimised'], top: 30 },
    grid: {
      top: 60,
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
    xAxis: { type: 'category', boundaryGap: false, data: days },
    yAxis: { type: 'value', name: 'Height (cm)' },
    series: [
      {
        name: 'Baseline',
        type: 'line',
        smooth: true,
        itemStyle: { color: '#bfbfbf' },
        lineStyle: { type: 'dashed' },
        data: baselineData,
      },
      {
        name: 'AI Optimised',
        type: 'line',
        smooth: true,
        areaStyle: { opacity: 0.15, color: '#52c41a' },
        itemStyle: { color: '#52c41a' },
        data: optimisedData,
      },
    ],
  });

  renderBar({
    title: { text: 'Final Metrics Comparison', left: 'center' },
    tooltip: { trigger: 'axis' },
    legend: { data: ['Baseline', 'AI Optimised'], top: 30 },
    grid: { top: 60, bottom: 0, containLabel: true },
    xAxis: {
      type: 'category',
      data: ['Height (cm)', 'Yield Score', 'Health Score', 'Growth Rate'],
    },
    yAxis: { type: 'value' },
    series: [
      {
        name: 'Baseline',
        type: 'bar',
        itemStyle: { color: '#bfbfbf' },
        data: [
          baselineData.at(-1),
          Math.round(((baselineData.at(-1) ?? 0) / 35) * 100),
          78,
          65,
        ],
      },
      {
        name: 'AI Optimised',
        type: 'bar',
        itemStyle: { color: '#52c41a' },
        data: [
          optimisedData.at(-1),
          Math.round(((optimisedData.at(-1) ?? 0) / 35) * 100),
          95,
          92,
        ],
      },
    ],
  });
});
</script>

<template>
  <div class="p-5">
    <!-- Scenario Parameters Comparison -->
    <Row :gutter="16">
      <Col :span="12">
        <Card title="Baseline Scenario">
          <Descriptions :column="1" bordered size="small">
            <Descriptions.Item label="Light Hours">
              {{ baseline.lightHours }}h
            </Descriptions.Item>
            <Descriptions.Item label="pH">
              {{ baseline.pH }}
            </Descriptions.Item>
            <Descriptions.Item label="EC">
              {{ baseline.ec }} mS/cm
            </Descriptions.Item>
            <Descriptions.Item label="Water Temp">
              {{ baseline.waterTemp }}°C
            </Descriptions.Item>
            <Descriptions.Item label="Humidity">
              {{ baseline.humidity }}%
            </Descriptions.Item>
            <Descriptions.Item label="Final Height">
              {{ baselineData.at(-1) }} cm
            </Descriptions.Item>
          </Descriptions>
        </Card>
      </Col>
      <Col :span="12">
        <Card title="AI Optimised Scenario">
          <template #extra>
            <Tag color="green">+{{ improvement }}% Improvement</Tag>
          </template>
          <Descriptions :column="1" bordered size="small">
            <Descriptions.Item label="Light Hours">
              {{ optimised.lightHours }}h
            </Descriptions.Item>
            <Descriptions.Item label="pH">
              {{ optimised.pH }}
            </Descriptions.Item>
            <Descriptions.Item label="EC">
              {{ optimised.ec }} mS/cm
            </Descriptions.Item>
            <Descriptions.Item label="Water Temp">
              {{ optimised.waterTemp }}°C
            </Descriptions.Item>
            <Descriptions.Item label="Humidity">
              {{ optimised.humidity }}%
            </Descriptions.Item>
            <Descriptions.Item label="Final Height">
              {{ optimisedData.at(-1) }} cm
            </Descriptions.Item>
          </Descriptions>
        </Card>
      </Col>
    </Row>

    <!-- Growth Curve Comparison -->
    <Card class="mt-4">
      <EchartsUI ref="lineChartRef" height="350px" />
    </Card>

    <!-- Bar Chart Comparison -->
    <Card class="mt-4">
      <EchartsUI ref="barChartRef" height="300px" />
    </Card>
  </div>
</template>
