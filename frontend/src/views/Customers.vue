<template>
  <div class="customers-container">
    <el-card shadow="never" header="客户名录">
      <el-table :data="tableData" style="width: 100%">
        <el-table-column label="企业标志" width="100">
          <template #default="scope">
            <el-image 
              style="width: 50px; height: 50px; border-radius: 4px" 
              :src="scope.row.logo" 
              fit="cover"
            >
              <template #error>
                <div class="image-slot">
                  <el-icon><Picture /></el-icon>
                </div>
              </template>
            </el-image>
          </template>
        </el-table-column>
        <el-table-column prop="name" label="客户名称" min-width="200" />
        <el-table-column prop="industry" label="所属行业" />
        <el-table-column prop="contact_person" label="联系人" />
        <el-table-column prop="region" label="所在区域" />
      </el-table>
    </el-card>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const tableData = ref([])

onMounted(async () => {
  const res = await axios.get('/api/customers/', {
    headers: { Authorization: `Bearer ${localStorage.getItem('token')}` }
  })
  tableData.value = res.data
})
</script>
