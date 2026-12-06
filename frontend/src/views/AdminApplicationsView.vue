<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { API_URL } from '../api.js'

const applications = ref([])
const router = useRouter()

onMounted(async () => {
  const token = sessionStorage.getItem('token')
  const response = await fetch(`${API_URL}/applications`, {
    headers: { Authorization: `Bearer ${token}` },
  })

  if (response.status === 401) {
    router.push('/admin')
    return
  }
  applications.value = await response.json()
})
</script>

<template>
  <section class="admin">
    <h1>Trader applications</h1>
    <table>
      <thead>
        <tr>
          <th>Ref</th><th>Business</th><th>Product</th>
          <th>Stall type</th><th>Submitted</th><th>Status</th><th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="app in applications" :key="app.id">
          <td>{{ app.id }}</td>
          <td>{{ app.business_name }}</td>
          <td>{{ app.product_type }}</td>
          <td>{{ app.stall_type }}</td>
          <td>{{ new Date(app.created_at).toLocaleDateString('en-GB') }}</td>
          <td>{{ app.status }}</td>
          <td><RouterLink :to="`/admin/applications/${app.id}`">View</RouterLink></td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

<style scoped>
.admin { max-width: 960px; margin: 32px auto; padding: 0 16px; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; padding: 8px; border-bottom: 1px solid #ddd; }
</style>