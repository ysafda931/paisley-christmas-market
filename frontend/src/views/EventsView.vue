<script setup>
import { ref, computed } from 'vue'

// Event list. Later this will come from Yusaf's back end
const events = [
  { title: 'Christmas Lights Switch-On', date: 'Sat 21st Nov', time: '5pm – 7pm', category: 'Family', price: 'Free', emoji: '✨' },
  { title: 'Eastern Stalls', date: 'Every Monday', time: '5pm – 11pm', category: 'Shopping', price: 'Free', emoji: '🎁' },
  { title: 'Central Market', date: 'Mon, Wed, Fri', time: '7pm – 10pm', category: 'Food & Drink', price: 'Free', emoji: '🍷' },
  { title: 'Beside Paisley Statue', date: 'Sat & Sun', time: '4pm – 8pm', category: 'Family', price: '£10 per person', emoji: '🎄' },
  { title: "Santa's Grotto", date: 'Weekends', time: '12pm – 6pm', category: 'Family', price: '£5 per child', emoji: '🎅' },
  { title: 'Live Christmas Music', date: 'Every Friday', time: '6pm – 9pm', category: 'Music', price: 'Free', emoji: '🎶' },
  { title: 'Hot Food Night', date: 'Every Thursday', time: '5pm – 11pm', category: 'Food & Drink', price: 'Free', emoji: '🌭' },
  { title: 'Carol Singing', date: 'Sun 20th Dec', time: '6pm – 8pm', category: 'Music', price: 'Free', emoji: '🎤' },
]

const categories = ['All', 'Family', 'Shopping', 'Food & Drink', 'Music']

// What the user has picked or typed
const selectedCategory = ref('All')
const search = ref('')

// Only show events that match the filter AND the search box
const filteredEvents = computed(() => {
  return events.filter((event) => {
    const matchesCategory =
      selectedCategory.value === 'All' || event.category === selectedCategory.value
    const matchesSearch = event.title
      .toLowerCase()
      .includes(search.value.toLowerCase())
    return matchesCategory && matchesSearch
  })
})
</script>

<template>
  <section class="page">
    <h1>What's On</h1>
    <p class="intro">Browse everything happening at Paisley Christmas Markets this season.</p>

    <!-- SEARCH BOX -->
    <input v-model="search" type="text" placeholder="Search events..." class="search" />

    <!-- CATEGORY BUTTONS -->
    <div class="filters">
      <button
        v-for="category in categories"
        :key="category"
        :class="{ active: selectedCategory === category }"
        @click="selectedCategory = category"
      >
        {{ category }}
      </button>
    </div>

    <!-- EVENT CARDS -->
    <div class="events-grid">
      <div v-for="event in filteredEvents" :key="event.title" class="event-card">
        <div class="event-image">{{ event.emoji }}</div>
        <div class="event-info">
          <span class="tag">{{ event.category }}</span>
          <h3>{{ event.title }}</h3>
          <p>📅 {{ event.date }}</p>
          <p>🕒 {{ event.time }}</p>
          <p class="price">{{ event.price }}</p>
        </div>
      </div>
    </div>

    <!-- NO RESULTS MESSAGE -->
    <p v-if="filteredEvents.length === 0" class="no-results">
      No events match your search.
    </p>
  </section>
</template>

<style scoped>
.intro {
  margin-bottom: 20px;
}

/* SEARCH */
.search {
  width: 100%;
  max-width: 400px;
  padding: 10px 14px;
  border: 2px solid var(--green);
  border-radius: 6px;
  font-size: 1rem;
  margin-bottom: 16px;
}

/* FILTER BUTTONS */
.filters {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 28px;
}

.filters button {
  padding: 8px 16px;
  border: 2px solid var(--green);
  background: white;
  color: var(--green);
  border-radius: 20px;
  cursor: pointer;
  font-weight: bold;
}

.filters button.active,
.filters button:hover {
  background: var(--green);
  color: white;
}

/* EVENT CARDS */
.events-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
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
  padding: 26px;
}

.event-info {
  padding: 16px;
}

.event-info h3 {
  color: var(--green);
  margin: 6px 0;
}

.tag {
  background: var(--gold);
  color: var(--green);
  font-size: 0.75rem;
  font-weight: bold;
  padding: 3px 10px;
  border-radius: 12px;
}

.price {
  color: var(--red);
  font-weight: bold;
  margin-top: 6px;
}

.no-results {
  text-align: center;
  margin-top: 30px;
  font-style: italic;
}
</style>