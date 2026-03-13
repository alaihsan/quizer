<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 flex items-center justify-center p-4">
    <div class="card w-full max-w-md text-center">
      <h1 class="text-3xl font-bold mb-2 gradient-text">🎮 Join Game</h1>
      <p class="text-gray-500 mb-8">Enter the game code to join</p>

      <form @submit.prevent="handleJoin" class="space-y-6">
        <div>
          <label class="block text-gray-700 font-semibold mb-2">Game Code</label>
          <input
            v-model="gameCode"
            type="text"
            required
            class="input-field text-center text-2xl tracking-widest uppercase"
            placeholder="ABC123"
            maxlength="6"
          />
        </div>

        <div>
          <label class="block text-gray-700 font-semibold mb-2">Your Name</label>
          <input
            v-model="playerName"
            type="text"
            required
            class="input-field"
            placeholder="Enter your name"
            minlength="2"
          />
        </div>

        <div v-if="error" class="bg-red-50 text-red-600 p-3 rounded-xl text-sm">
          {{ error }}
        </div>

        <button type="submit" :disabled="loading" class="btn-primary w-full">
          {{ loading ? 'Joining...' : 'Join Game' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const gameCode = ref('')
const playerName = ref('')
const error = ref('')
const loading = ref(false)

const handleJoin = async () => {
  error.value = ''
  loading.value = true

  // TODO: Implement game join logic with backend
  setTimeout(() => {
    router.push(`/game/${gameCode.value.toUpperCase()}`)
    loading.value = false
  }, 1000)
}
</script>
