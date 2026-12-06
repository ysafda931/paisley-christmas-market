<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { API_URL } from '../api.js'

const route = useRoute()
const router = useRouter()
const app = ref(null)
const message = ref('')
const headers = { Authorization: `Bearer ${sessionStorage.getItem('token')}` }

onMounted(async () => {
  const response = await fetch(`${API_URL}/applications/${route.params.id}`, { headers })
  if (response.status === 401) return router.push('/admin')
  app.value = await response.json()
})

async function setStatus(status) {
  const response = await fetch(`${API_URL}/applications/${route.params.id}/status`, {
    method: 'PATCH',
    headers: { ...headers, 'Content-Type': 'application/json' },
    body: JSON.stringify({ status }),
  })
  if (response.ok) {
    app.value = await response.json()
    message.value = `Application ${status}.`
  }
}
</script>

<template>
  <section class="admin" v-if="app">
    <RouterLink to="/admin/applications">← Back to list</RouterLink>
    <h1>Ref {{ app.id }} – {{ app.business_name }} ({{ app.status }})</h1>

    <dl>
      <dt>Full name</dt><dd>{{ app.full_name }}</dd>
      <dt>Email</dt><dd>{{ app.email }}</dd>
      <dt>Phone</dt><dd>{{ app.phone }}</dd>
      <dt>Description</dt><dd>{{ app.description }}</dd>
      <dt>Product type</dt><dd>{{ app.product_type }}</dd>
      <dt>Business age</dt><dd>{{ app.business_age }}</dd>
      <dt>Stall</dt><dd>{{ app.stall_type }}, {{ app.stall_size }}, {{ app.stall_date }}</dd>
      <dt>Consent given</dt><dd>{{ app.consent ? 'Yes' : 'No' }}</dd>
    </dl>

    <div class="actions">
      <button class="approve" @click="setStatus('approved')">Approve</button>
      <button class="reject" @click="setStatus('rejected')">Reject</button>
    </div>
    <p v-if="message">{{ message }}</p>
  </section>
</template>

<style scoped>
.admin { max-width: 720px; margin: 32px auto; padding: 0 16px; }
dl { display: grid; grid-template-columns: 160px 1fr; gap: 8px; }
dt { font-weight: 600; }
.actions { display: flex; gap: 12px; margin-top: 16px; }
.approve { background: #2e7d32; color: white; padding: 10px 20px; }
.reject { background: #b00020; color: white; padding: 10px 20px; }
</style>