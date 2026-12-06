<script setup>
import { reactive, ref } from 'vue'
import { API_URL } from '../api.js'

const form = reactive({
  full_name: '',
  business_name: '',
  description: '',
  email: '',
  phone: '',
  product_type: '',
  business_age: '',
  stall_type: '',
  stall_date: '',
  stall_size: '',
  consent: false,
})

const message = ref('')

async function submitForm() {
  const response = await fetch(`${API_URL}/applications`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(form),
  })
  const data = await response.json()

  if (response.ok) {
    message.value = `Application received! Your reference number is ${data.id}.`
  } else {
    message.value = 'Something went wrong. Please check the form.'
  }
}


</script>

<template>
    <form class="trader-form" @submit.prevent="submitForm">

    <h1>Interested in being a trader? Fill out below</h1>

    <label for="full_name">Full name</label>
    <input id="full_name" v-model="form.full_name" required />

    <label for="business_name">Business name</label>
    <input id="business_name" v-model="form.business_name" required />

    <label for="description">Describe your business</label>
    <textarea id="description" v-model="form.description" rows="4" required></textarea>

    <label for="email">Email</label>
    <input id="email" type="email" v-model="form.email" required/>

    <label for="phone">Telephone number</label>
    <input id="phone" type="tel" v-model="form.phone" required/>  
   
        <label for="product_type">Product type</label>
    <select id="product_type" v-model="form.product_type" required>
      <option value="" disabled>Select a product type</option>
      <option>Food</option>
      <option>Drinks</option>
      <option>Crafts</option>
      <option>Gifts</option>
      <option>Clothing</option>
      <option>Other</option>
    </select>

    <label for="business_age">How long has your business been running?</label>
    <select id="business_age" v-model="form.business_age" required>
      <option value="" disabled>Select</option>
      <option>Less than 1 year</option>
      <option>1-2 years</option>
      <option>3-5 years</option>
      <option>Over 5 years</option>
    </select>

    <label for="stall_size">Stall size</label>
    <select id="stall_size" v-model="form.stall_size" required>
      <option value="" disabled>Select a size</option>
      <option>Small</option>
      <option>Medium</option>
      <option>Large</option>
    </select>

    <label for="stall_date">Preferred stall date</label>
    <input id="stall_date" type="date" v-model="form.stall_date"
           min="2026-11-21" max="2026-12-23" />

        <fieldset>
      <legend>Stall type</legend>
      <label>
        <input type="radio" value="Standard" v-model="form.stall_type" required/>
        Standard
      </label>
      <label>
        <input type="radio" value="Taster" v-model="form.stall_type" required/>
        Taster (for new businesses)
      </label>
    </fieldset>

    <label>
      <input type="checkbox" v-model="form.consent" required/>
      I agree to my data being stored to process this application
    </label>


        <button type="submit">Submit application</button>

        <p v-if="message">{{ message }}</p>
  </form>

  

</template>

<style scoped>
.trader-form {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-width: 500px;
  margin: 0 auto;
  padding: 24px 16px;
}
</style>