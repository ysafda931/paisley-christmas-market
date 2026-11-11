import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/events', name: 'events', component: () => import('../views/EventsView.vue') },
    { path: '/plan-visit', name: 'plan-visit', component: () => import('../views/PlanVisitView.vue') },
    { path: '/traders', name: 'traders', component: () => import('../views/TradersView.vue') },
    { path: '/tickets', name: 'tickets', component: () => import('../views/ComingSoonView.vue') },
    { path: '/account', name: 'account', component: () => import('../views/ComingSoonView.vue') },
  ],
})

export default router