<script setup>
import { RouterLink } from 'vue-router'

// Featured events (from Yusaf's wireframe)
// Later this will come from Yusaf's back end instead
const featuredEvents = [
  {
    title: 'Eastern Stalls',
    when: 'Mondays, 5pm – 11pm',
    price: 'Free entry',
    emoji: '🎁',
  },
  {
    title: 'Central Market',
    when: 'Mon, Wed, Fri, 7pm – 10pm',
    price: 'Free entry',
    emoji: '🍷',
  },
  {
    title: 'Beside Paisley Statue',
    when: 'Sat & Sun, 4pm – 8pm',
    price: '£10 per person',
    emoji: '🎄',
  },
]
</script>

<template>
  <!-- HERO: big welcome banner at the top -->
  <section class="hero">
    <div class="hero-text">
      <h1>Paisley Christmas Markets</h1>
      <p class="dates">Sat 21st Nov – Wed 23rd Dec</p>
      <p class="tagline">
        A traditional Christmas market in the heart of Paisley.
        Festive food, handmade gifts and live entertainment for all the family.
      </p>
      <RouterLink to="/events" class="btn btn-gold">See What's On</RouterLink>
    </div>
  </section>

  <section class="page">
    <!-- TRADER BANNER -->
    <RouterLink to="/traders" class="trader-banner">
      <span>Interested in selling at the market?</span>
      <strong>Apply to be a trader →</strong>
    </RouterLink>

    <!-- FEATURED EVENTS -->
    <h2>Featured Events</h2>
    <div class="events-grid">
      <div v-for="event in featuredEvents" :key="event.title" class="event-card">
        <div class="event-image">{{ event.emoji }}</div>
        <div class="event-info">
          <h3>{{ event.title }}</h3>
          <p>{{ event.when }}</p>
          <p class="price">{{ event.price }}</p>
          <RouterLink to="/events" class="btn btn-green">More info</RouterLink>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* HERO BANNER */
.hero {
  background: linear-gradient(135deg, var(--green), #2e5a3f);
  color: white;
  padding: 80px 20px;
  text-align: center;
}

.hero h1 {
  font-size: 2.6rem;
  color: var(--gold);
  margin-bottom: 8px;
}

.dates {
  font-size: 1.3rem;
  font-weight: bold;
  margin-bottom: 16px;
}

.tagline {
  max-width: 600px;
  margin: 0 auto 28px;
}

/* BUTTONS */
.btn {
  display: inline-block;
  padding: 10px 22px;
  border-radius: 6px;
  text-decoration: none;
  font-weight: bold;
}

.btn-gold {
  background: var(--gold);
  color: var(--green);
}

.btn-gold:hover {
  background: #e6b860;
}

.btn-green {
  background: var(--green);
  color: white;
  margin-top: 10px;
  font-size: 0.9rem;
  padding: 8px 16px;
}

/* TRADER BANNER */
.trader-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 10px;
  background: var(--red);
  color: white;
  padding: 18px 24px;
  border-radius: 8px;
  text-decoration: none;
  margin-bottom: 40px;
}

.trader-banner:hover {
  background: #8f1e18;
}

/* FEATURED EVENTS */
h2 {
  color: var(--green);
  margin-bottom: 20px;
}

.events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 24px;
}

.event-card {
  background: white;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.event-image {
  background: var(--green);
  font-size: 3rem;
  text-align: center;
  padding: 30px;
}

.event-info {
  padding: 18px;
}

.event-info h3 {
  color: var(--green);
}

.price {
  color: var(--red);
  font-weight: bold;
}
</style>