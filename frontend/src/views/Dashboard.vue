<template>
  <div class="dashboard-container">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-header">总服务费收入</div>
          <div class="stat-value">¥ {{ stats.total_revenue.toLocaleString() }}</div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-header">客户总数</div>
          <div class="stat-value">{{ stats.customer_count }}</div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-header">服务项目数</div>
          <div class="stat-value">{{ stats.project_count }}</div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="chart-row">
      <el-col :span="16">
        <el-card shadow="hover" header="月度收入趋势">
          <div ref="lineChartRef" class="chart-box"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover" header="服务类型占比">
          <div ref="pieChartRef" class="chart-box"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import axios from 'axios'

const stats = ref({
  total_revenue: 0,
  customer_count: 0,
  project_count: 0
})

const lineChartRef = ref<HTMLElement | null>(null)
const pieChartRef = ref<HTMLElement | null>(null)

let lineChartInstance: echarts.ECharts | null = null
let pieChartInstance: echarts.ECharts | null = null

const handleResize = () => {
  lineChartInstance?.resize()
  pieChartInstance?.resize()
}

const initCharts = async () => {
  // 等待 DOM 完全渲染
  await nextTick()
  await new Promise(resolve => setTimeout(resolve, 100))

  try {
    const auth = { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } }
    const [trendRes, projectsRes, recordsRes] = await Promise.all([
      axios.get('/api/stats/revenue_trend', auth),
      axios.get('/api/projects/', auth),
      axios.get('/api/records/', auth),
    ])

    const trendData: { month: string; amount: number }[] = trendRes.data
    const projects: { id: number; name: string }[] = projectsRes.data
    const records: { project: { id: number; name: string }; amount: number }[] = recordsRes.data

    // 折线图：月度收入趋势
    if (lineChartRef.value) {
      lineChartInstance = echarts.init(lineChartRef.value)
      lineChartInstance.setOption({
        tooltip: { trigger: 'axis', formatter: (params: any) => `${params[0].name}<br/>¥ ${Number(params[0].value).toLocaleString()}` },
        grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
        xAxis: { type: 'category', data: trendData.map(d => d.month), boundaryGap: false },
        yAxis: { type: 'value', axisLabel: { formatter: (v: number) => `¥${(v / 10000).toFixed(0)}万` } },
        series: [{
          data: trendData.map(d => d.amount),
          type: 'line',
          smooth: true,
          color: '#409eff',
          areaStyle: { color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(64,158,255,0.3)' }, { offset: 1, color: 'rgba(64,158,255,0.02)' }]) }
        }]
      })
    }

    // 饼图：按服务项目聚合收入
    const projectRevenue: Record<string, number> = {}
    records.forEach((r: any) => {
      const name = r.project?.name || '其他'
      projectRevenue[name] = (projectRevenue[name] || 0) + r.amount
    })
    const pieData = Object.entries(projectRevenue).map(([name, value]) => ({ name, value }))
    // 若无数据，用默认演示数据
    const finalPieData = pieData.length > 0 ? pieData : [
      { value: 1048, name: '软件开发' },
      { value: 735, name: '咨询服务' },
      { value: 580, name: '系统维护' }
    ]

    if (pieChartRef.value) {
      pieChartInstance = echarts.init(pieChartRef.value)
      pieChartInstance.setOption({
        tooltip: { trigger: 'item', formatter: '{b}: ¥{c} ({d}%)' },
        legend: { orient: 'vertical', left: 'left', top: 'center' },
        series: [{
          type: 'pie',
          radius: ['40%', '70%'],
          center: ['60%', '50%'],
          data: finalPieData,
          emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0,0,0,0.5)' } },
          label: { formatter: '{b}\n{d}%' }
        }]
      })
    }

    window.addEventListener('resize', handleResize)
  } catch (error) {
    console.error('图表数据加载失败', error)
  }
}

onMounted(async () => {
  try {
    const auth = { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } }
    const overviewRes = await axios.get('/api/stats/overview', auth)
    stats.value = overviewRes.data
  } catch (error) {
    console.error('概览数据加载失败', error)
  }
  initCharts()
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  lineChartInstance?.dispose()
  pieChartInstance?.dispose()
})
</script>

<style scoped>
.dashboard-container {
  padding: 10px;
}
.stat-card {
  text-align: center;
  padding: 20px 0;
}
.stat-header {
  color: #909399;
  font-size: 14px;
  margin-bottom: 10px;
}
.stat-value {
  color: #303133;
  font-size: 28px;
  font-weight: bold;
}
.chart-row {
  margin-top: 20px;
}
.chart-box {
  height: 350px;
}
</style>
