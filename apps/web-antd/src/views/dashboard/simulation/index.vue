<script lang="ts" setup>
import type { EchartsUIType } from '@vben/plugins/echarts';

import { computed, onMounted, ref, watch } from 'vue';

import { EchartsUI, useEcharts } from '@vben/plugins/echarts';
import {
  Button,
  Card,
  Col,
  Divider,
  Row,
  Select,
  Slider,
  Statistic,
} from 'ant-design-vue';

const chartRef = ref<EchartsUIType>();
const { renderEcharts } = useEcharts(chartRef);

// Plant type options
const plantOptions = [
  { label: 'Lettuce', value: 'lettuce' },
  { label: 'Tomato', value: 'tomato' },
  { label: 'Basil', value: 'basil' },
  { label: 'Strawberry', value: 'strawberry' },
  { label: 'Spinach', value: 'spinach' },
];

// Parameter state
const selectedPlant = ref('lettuce');
const params = ref({
  lightHours: 16,
  pH: 6.0,
  ec: 1.5,
  waterTemp: 22,
  airTemp: 24,
  humidity: 65,
});

// Simple growth model simulation
function simulateGrowth(p: typeof params.value) {
  const days = 30;
  const data: number[] = [];

  // Base growth rate influenced by parameters
  const phFactor = 1 - Math.abs(p.pH - 6.0) * 0.15;
  const ecFactor = 1 - Math.abs(p.ec - 1.5) * 0.1;
  const lightFactor = Math.min(p.lightHours / 16, 1.2);
  const tempFactor = 1 - Math.abs(p.waterTemp - 22) * 0.03;
  const humidityFactor = 1 - Math.abs(p.humidity - 65) * 0.005;

  const growthRate =
    0.8 * phFactor * ecFactor * lightFactor * tempFactor * humidityFactor;

  let height = 2;
  for (let i = 0; i < days; i++) {
    height += growthRate * (1 + Math.random() * 0.2 - 0.1);
    data.push(Number(height.toFixed(1)));
  }
  return data;
}

const growthData = computed(() => simulateGrowth(params.value));

const predictedYield = computed(() => {
  const finalHeight = growthData.value.at(-1) ?? 0;
  return Math.round((finalHeight / 35) * 100);
});

function updateChart() {
  renderEcharts({
    title: {
      text: `Simulated Growth: ${selectedPlant.value.charAt(0).toUpperCase() + selectedPlant.value.slice(1)}`,
      left: 'center',
    },
    tooltip: { trigger: 'axis' },
    grid: {
      top: 50,
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true,
    },
    xAxis: {
      type: 'category',
      boundaryGap: false,
      data: Array.from({ length: 30 }, (_, i) => `Day ${i + 1}`),
    },
    yAxis: { type: 'value', name: 'Height (cm)' },
    series: [
      {
        name: 'Projected Height',
        type: 'line',
        smooth: true,
        areaStyle: { opacity: 0.2, color: '#52c41a' },
        itemStyle: { color: '#52c41a' },
        data: growthData.value,
      },
    ],
  });
}

onMounted(updateChart);
watch([params, selectedPlant], updateChart, { deep: true });
</script>

<template>
  <div class="p-5">
    <Row :gutter="16">
      <!-- Left: Parameter Panel -->
      <Col :span="8">
        <Card title="Environment Parameters">
          <div class="mb-4">
            <label class="mb-1 block font-medium">Plant Type</label>
            <Select
              v-model:value="selectedPlant"
              :options="plantOptions"
              class="w-full"
            />
          </div>

          <Divider />

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >Light Hours: {{ params.lightHours }}h</label
            >
            <Slider
              v-model:value="params.lightHours"
              :min="4"
              :max="24"
              :step="1"
            />
          </div>

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >pH Level: {{ params.pH }}</label
            >
            <Slider
              v-model:value="params.pH"
              :min="4"
              :max="9"
              :step="0.1"
            />
          </div>

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >EC (mS/cm): {{ params.ec }}</label
            >
            <Slider
              v-model:value="params.ec"
              :min="0.5"
              :max="4"
              :step="0.1"
            />
          </div>

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >Water Temp: {{ params.waterTemp }}°C</label
            >
            <Slider
              v-model:value="params.waterTemp"
              :min="15"
              :max="35"
              :step="1"
            />
          </div>

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >Air Temp: {{ params.airTemp }}°C</label
            >
            <Slider
              v-model:value="params.airTemp"
              :min="15"
              :max="40"
              :step="1"
            />
          </div>

          <div class="mb-4">
            <label class="mb-1 block font-medium"
              >Humidity: {{ params.humidity }}%</label
            >
            <Slider
              v-model:value="params.humidity"
              :min="30"
              :max="90"
              :step="1"
            />
          </div>

          <Button type="primary" block @click="updateChart">
            Run Simulation
          </Button>
        </Card>
      </Col>

      <!-- Right: Chart and Results -->
      <Col :span="16">
        <Row :gutter="16" class="mb-4">
          <Col :span="12">
            <Card>
              <Statistic
                title="Predicted Yield Score"
                :value="predictedYield"
                suffix="/ 100"
                :value-style="{
                  color: predictedYield > 70 ? '#3f8600' : '#cf1322',
                }"
              />
            </Card>
          </Col>
          <Col :span="12">
            <Card>
              <Statistic
                title="Final Height Projection"
                :value="growthData.at(-1) ?? 0"
                suffix="cm"
                :precision="1"
              />
            </Card>
          </Col>
        </Row>

        <Card>
          <EchartsUI ref="chartRef" height="450px" />
        </Card>
      </Col>
    </Row>
  </div>
</template>
