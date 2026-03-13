<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 flex items-center justify-center p-4">
    <div class="card w-full max-w-md">
      <h2 class="text-3xl font-bold text-center mb-2 gradient-text">Create Account 🎉</h2>
      <p class="text-gray-500 text-center mb-8">Join Quizera and start playing!</p>

      <form @submit.prevent="handleRegister" class="space-y-4">
        <div>
          <label class="block text-gray-700 font-semibold mb-2">Username</label>
          <input
            v-model="username"
            type="text"
            required
            class="input-field"
            placeholder="quizmaster123"
            minlength="3"
          />
        </div>

        <div>
          <label class="block text-gray-700 font-semibold mb-2">Email</label>
          <input
            v-model="email"
            type="email"
            required
            class="input-field"
            placeholder="your@email.com"
          />
        </div>

        <div>
          <label class="block text-gray-700 font-semibold mb-2">Full Name</label>
          <input
            v-model="fullName"
            type="text"
            class="input-field"
            placeholder="John Doe"
          />
        </div>

        <div>
          <label class="block text-gray-700 font-semibold mb-2">Password</label>
          <input
            v-model="password"
            type="password"
            required
            class="input-field"
            placeholder="••••••••"
            minlength="6"
          />
        </div>

        <div v-if="error" class="bg-red-50 text-red-600 p-3 rounded-xl text-sm">
          {{ error }}
        </div>

        <button type="submit" :disabled="loading" class="btn-primary w-full">
          {{ loading ? 'Creating account...' : 'Create Account' }}
        </button>
      </form>

      <p class="text-center mt-6 text-gray-600">
        Already have an account?
        <router-link to="/login" class="text-primary font-semibold hover:underline">
          Sign in
        </router-link>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const username = ref('')
const email = ref('')
const fullName = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

const handleRegister = async () => {
  error.value = ''
  loading.value = true

  try {
    await authStore.register({
      username: username.value,
      email: email.value,
      full_name: fullName.value,
      password: password.value,
    })
    router.push({ name: 'Login' })
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>
