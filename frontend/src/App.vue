<template>
  <div class="min-h-screen">
    <!-- Navbar -->
    <nav class="bg-white/10 backdrop-blur-md border-b border-white/20">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex items-center justify-between h-16">
          <router-link to="/" class="text-2xl font-bold text-white">
            🎮 Quizera
          </router-link>
          
          <div class="flex items-center space-x-4">
            <template v-if="authStore.isAuthenticated">
              <router-link to="/dashboard" class="text-white hover:text-accent transition">
                Dashboard
              </router-link>
              <router-link to="/quizzes" class="text-white hover:text-accent transition">
                Quizzes
              </router-link>
              <button @click="handleLogout" class="btn-secondary text-sm py-2 px-4">
                Logout
              </button>
            </template>
            <template v-else>
              <router-link to="/login" class="text-white hover:text-accent transition">
                Login
              </router-link>
              <router-link to="/register" class="btn-primary text-sm py-2 px-4">
                Sign Up
              </router-link>
            </template>
          </div>
        </div>
      </div>
    </nav>

    <!-- Main Content -->
    <main class="flex-1">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

const authStore = useAuthStore()
const router = useRouter()

const handleLogout = () => {
  authStore.logout()
  router.push({ name: 'Home' })
}
</script>

<style scoped>
.min-h-screen {
  min-height: 100vh;
}
</style>
