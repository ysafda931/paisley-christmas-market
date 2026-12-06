<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { API_URL } from '../api.js'

const email = ref('')
const password = ref('')
const error = ref('')
const router = useRouter()

async function login() {
  error.value = ''
  const body = new URLSearchParams({ username: email.value, password: password.value })

  const response = await fetch(`${API_URL}/login`, { method: 'POST', body })

  if (response.ok) {
    const data = await response.json()
    sessionStorage.setItem('token', data.access_token)
    router.push('/admin/applications')
  } else {
    error.value = 'Incorrect email or password'
  }
}
</script>

<template>
  <form class="login" @submit.prevent="login">
    <h1>Admin login</h1>

    <label for="email">Email</label>
    <input id="email" type="email" v-model="email" required />

    <label for="password">Password</label>
    <input id="password" type="password" v-model="password" required />

    <p v-if="error" class="error">{{ error }}</p>
    <button type="submit">Log in</button>
  </form>
</template>

<style scoped>
.login { display: flex; flex-direction: column; gap: 8px; max-width: 360px; margin: 48px auto; padding: 0 16px; }
.error { color: #b00020; }
</style>