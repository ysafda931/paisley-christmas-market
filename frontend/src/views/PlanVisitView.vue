<script setup>
// Travel options (from Yusaf's wireframe)
const travel = [
  { icon: '🚆', title: 'By train', text: 'Paisley Gilmour Street station is a 5 minute walk from the market.' },
  { icon: '🚌', title: 'By bus', text: 'Take the A1 or B3 bus to Paisley town centre.' },
  { icon: '🚶', title: 'On foot', text: 'Follow the Paisley park route from the town centre.' },
  { icon: '🚗', title: 'By car', text: 'Parking is available nearby for £5 per day.' },
]
</script>

<template>
  <section class="page">
    <h1>Plan Your Visit</h1>

    <!-- DATES AND LOCATION -->
    <div class="info-row">
      <div class="info-box">
        <h2>📅 Dates & Times</h2>
        <p><strong>Sat 21st Nov – Wed 23rd Dec</strong></p>
        <p>Open daily, 3pm – 12am</p>
      </div>
      <div class="info-box">
        <h2>📍 Location</h2>
        <p><strong>County Square, Paisley</strong></p>
        <p>Right in the town centre, next to the train station.</p>
      </div>
    </div>

    <!-- MAP -->
    <h2>Find Us</h2>
    <div class="map">
      <iframe
        src="https://www.google.com/maps?q=County+Square,+Paisley&output=embed"
        loading="lazy"
        title="Map of Paisley Christmas Market"
      ></iframe>
    </div>

    <!-- GETTING THERE -->
    <h2>Getting There</h2>
    <div class="travel-grid">
      <div v-for="option in travel" :key="option.title" class="travel-card">
        <div class="icon">{{ option.icon }}</div>
        <h3>{{ option.title }}</h3>
        <p>{{ option.text }}</p>
      </div>
    </div>

    <!-- ACCESSIBILITY -->
    <div class="accessibility">
      <h2>♿ Accessibility</h2>
      <p>
        The market has wheelchair-friendly access throughout. If needed, we can
        provide language interpreters for ESOL visitors. Contact us before your
        visit and we'll help you plan.
      </p>
    </div>
  </section>
</template>

<style scoped>
h2 {
  color: var(--green);
  margin: 32px 0 14px;
}

/* DATES AND LOCATION */
.info-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
}

.info-box {
  background: white;
  padding: 20px;
  border-radius: 10px;
  border-left: 6px solid var(--gold);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.info-box h2 {
  margin-top: 0;
  font-size: 1.2rem;
}

/* MAP */
.map iframe {
  width: 100%;
  height: 350px;
  border: 0;
  border-radius: 10px;
}

/* TRAVEL */
.travel-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
}

.travel-card {
  background: white;
  padding: 20px;
  border-radius: 10px;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}

.icon {
  font-size: 2.2rem;
}

.travel-card h3 {
  color: var(--green);
  margin: 6px 0;
}

/* ACCESSIBILITY */
.accessibility {
  background: var(--green);
  color: white;
  padding: 24px;
  border-radius: 10px;
  margin-top: 36px;
}

.accessibility h2 {
  color: var(--gold);
  margin-top: 0;
}
</style>