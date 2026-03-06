<template>
  <div class="records-container">
    <el-card shadow="never">
      <template #header>
        <div class="card-header">
          <span>费用记录管理</span>
          <el-button type="primary" @click="handleAdd">新增记录</el-button>
        </div>
      </template>
      
      <el-table :data="tableData" style="width: 100%" v-loading="loading">
        <el-table-column prop="billing_date" label="账单日期" width="180">
          <template #default="scope">
            {{ new Date(scope.row.billing_date).toLocaleDateString() }}
          </template>
        </el-table-column>
        <el-table-column prop="customer.name" label="客户名称" />
        <el-table-column prop="project.name" label="服务项目" />
        <el-table-column prop="amount" label="金额 (元)">
          <template #default="scope">
            ¥ {{ scope.row.amount.toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.status === '已确认' ? 'success' : 'info'">{{ scope.row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="scope">
            <el-button size="small" @click="handleEdit(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(scope.row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 新增/编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑记录' : '新增记录'">
      <el-form :model="form" label-width="100px">
        <el-form-item label="客户">
          <el-select v-model="form.customer_id" placeholder="选择客户">
            <el-option v-for="c in customers" :key="c.id" :label="c.name" :value="c.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="项目">
          <el-select v-model="form.project_id" placeholder="选择项目">
            <el-option v-for="p in projects" :key="p.id" :label="p.name" :value="p.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="金额">
          <el-input-number v-model="form.amount" :min="0" style="width: 100%" />
        </el-form-item>
        <el-form-item label="日期">
          <el-date-picker v-model="form.billing_date" type="date" placeholder="选择日期" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveRecord">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessageBox, ElMessage } from 'element-plus'
import axios from 'axios'

interface Record {
  id: number
  billing_date: string
  amount: number
  status: string
  customer: { id: number; name: string }
  project: { id: number; name: string }
  customer_id: string
  project_id: string
}

interface Option {
  id: number
  name: string
}

const tableData = ref<Record[]>([])
const loading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const form = ref<{
  id: number | null
  customer_id: string
  project_id: string
  amount: number
  billing_date: Date
  status: string
}>({
  id: null,
  customer_id: '',
  project_id: '',
  amount: 0,
  billing_date: new Date(),
  status: '已确认'
})

const customers = ref<Option[]>([])
const projects = ref<Option[]>([])

const loadData = async () => {
  loading.value = true
  try {
    const auth = { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } }
    const res = await axios.get('/api/records/', auth)
    tableData.value = res.data
    
    // 加载下拉列表
    const cRes = await axios.get('/api/customers/', auth)
    customers.value = cRes.data
    const pRes = await axios.get('/api/projects/', auth)
    projects.value = pRes.data
  } finally {
    loading.value = false
  }
}

const handleAdd = () => {
  isEdit.value = false
  form.value = { id: null, customer_id: '', project_id: '', amount: 0, billing_date: new Date(), status: '已确认' }
  dialogVisible.value = true
}

const handleEdit = (row: Record) => {
  isEdit.value = true
  form.value = {
    id: row.id,
    customer_id: String(row.customer?.id || row.customer_id || ''),
    project_id: String(row.project?.id || row.project_id || ''),
    amount: row.amount,
    billing_date: new Date(row.billing_date),
    status: row.status
  }
  dialogVisible.value = true
}

const handleDelete = (row: any) => {
  // 核心要求：使用 UI 设计进行删除提示
  ElMessageBox.confirm(
    `确定要删除客户 "${row.customer.name}" 的这项费用记录吗？此操作不可逆。`,
    '系统提示',
    {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'warning',
      confirmButtonClass: 'el-button--danger' // 加红提示警示
    }
  ).then(async () => {
    try {
      await axios.delete(`/api/records/${row.id}`, {
        headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
      })
      ElMessage.success('记录已安全删除')
      loadData()
    } catch (e) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {
    // 用户取消删除
  })
}

const saveRecord = async () => {
  try {
    const auth = { headers: { Authorization: `Bearer ${localStorage.getItem('token')}` } }
    if (isEdit.value) {
      // 简化演示：编辑逻辑略
    } else {
      await axios.post('/api/records/', form.value, auth)
      ElMessage.success('新增记录成功')
    }
    dialogVisible.value = false
    loadData()
  } catch (e) {
    ElMessage.error('提交失败')
  }
}

onMounted(loadData)
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
