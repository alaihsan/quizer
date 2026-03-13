<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4 max-w-2xl">
      <div class="card">
        <h1 class="text-3xl font-bold mb-6 text-white">👤 Profile</h1>
        
        <div v-if="loading" class="text-center text-white">
          Loading...
        </div>
        
        <div v-else class="space-y-6">
          <!-- Avatar -->
          <div class="text-center">
            <div class="w-24 h-24 rounded-full bg-white/20 mx-auto flex items-center justify-center text-5xl mb-4">
              {{ user?.avatar || '👤' }}
            </div>
          </div>
          
          <!-- Stats -->
          <div class="grid grid-cols-3 gap-4">
            <div class="bg-white/10 rounded-xl p-4 text-center">
              <p class="text-2xl font-bold text-accent">{{ stats.quizzesPlayed }}</p>
              <p class="text-white/60 text-sm">Quizzes</p>
            </div>
            <div class="bg-white/10 rounded-xl p-4 text-center">
              <p class="text-2xl font-bold text-accent">{{ stats.wins }}</p>
              <p class="text-white/60 text-sm">Wins</p>
            </div>
            <div class="bg-white/10 rounded-xl p-4 text-center">
              <p class="text-2xl font-bold text-accent">{{ stats.totalPoints }}</p>
              <p class="text-white/60 text-sm">Points</p>
            </div>
          </div>
          
          <!-- Info -->
          <div class="space-y-4">
            <div>
              <label class="block text-white/60 text-sm mb-1">Username</label>
              <p class="text-white text-lg">{{ user?.username }}</p>
            </div>
            <div>
              <label class="block text-white/60 text-sm mb-1">Email</label>
              <p class="text-white text-lg">{{ user?.email }}</p>
            </div>
            <div>
              <label class="block text-white/60 text-sm mb-1">Full Name</label>
              <p class="text-white text-lg">{{ user?.full_name || 'Not set' }}</p>
            </div>
          </div>
          
          <button @click="handleLogout" class="btn-secondary w-full">
            Logout
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const loading = ref(true)
const stats = ref({
  quizzesPlayed: 0,
  wins: 0,
  totalPoints: 0,
})

const user = computed(() => authStore.user)

onMounted(async () => {
  if (!authStore.user) {
    await authStore.fetchUser()
  }
  
  // TODO: Fetch user stats from backend
  stats.value = {
    quizzesPlayed: 12,
    wins: 5,
    totalPoints: 4580,
  }
  
  loading.value = false
})

const handleLogout = () => {
  authStore.logout()
  router.push({ name: 'Home' })
}
</script>
