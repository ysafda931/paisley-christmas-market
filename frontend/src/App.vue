<script setup>
import { RouterLink, RouterView } from 'vue-router'
</script>

<template>
  <!-- NAVBAR: shows on every page -->
  <header class="navbar">
    <RouterLink to="/" class="logo">🎄 Paisley Christmas Market</RouterLink>
    <nav>
      <RouterLink to="/">Home</RouterLink>
      <RouterLink to="/events">Events</RouterLink>
      <RouterLink to="/plan-visit">Plan Visit</RouterLink>
      <RouterLink to="/traders">Traders</RouterLink>
      <RouterLink to="/tickets">Tickets</RouterLink>
      <RouterLink to="/account">Account</RouterLink>
    </nav>
  </header>

  <!-- PAGE CONTENT: changes depending on which link you click -->
  <main>
    <RouterView />
  </main>

  <!-- FOOTER: shows on every page -->
  <footer class="footer">
    <p>Contact: 0123 456 7890 | contactpmarket@email.com</p>
    <p>
      <a href="#">Privacy Policy</a> |
      <a href="#">Twitter</a> ·
      <a href="#">Instagram</a> ·
      <a href="#">Facebook</a>
    </p>
  </footer>
</template>

<style scoped>
.navbar {
  background: var(--green);
  padding: 16px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

.logo {
  color: var(--gold);
  font-weight: bold;
  font-size: 1.2rem;
  text-decoration: none;
}

nav {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}

nav a {
  color: white;
  text-decoration: none;
}

nav a:hover {
  color: var(--gold);
}

/* Highlights the page you're currently on */
nav a.router-link-exact-active {
  color: var(--gold);
  font-weight: bold;
}

main {
  min-height: 70vh;
}

.footer {
  background: var(--green);
  color: white;
  text-align: center;
  padding: 20px;
  font-size: 0.9rem;
}

.footer a {
  color: var(--gold);
}
</style>