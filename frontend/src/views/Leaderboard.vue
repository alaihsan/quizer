<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4 max-w-4xl">
      <div class="card">
        <h1 class="text-3xl font-bold mb-6 text-white">🏆 Leaderboard</h1>
        
        <div v-if="loading" class="text-center text-white">
          Loading...
        </div>
        
        <div v-else class="space-y-4">
          <div
            v-for="(entry, index) in leaderboard"
            :key="entry.id"
            :class="[
              'flex items-center gap-4 p-4 rounded-xl',
              index === 0 ? 'bg-yellow-400/20 border-2 border-yellow-400' :
              index === 1 ? 'bg-gray-300/20 border-2 border-gray-300' :
              index === 2 ? 'bg-orange-400/20 border-2 border-orange-400' :
              'bg-white/10 border border-white/20'
            ]"
          >
            <div class="text-2xl font-bold text-white w-12">
              {{ index === 0 ? '🥇' : index === 1 ? '🥈' : index === 2 ? '🥉' : `#${index + 1}` }}
            </div>
            <div class="w-12 h-12 rounded-full bg-white/20 flex items-center justify-center text-2xl">
              {{ entry.avatar || '👤' }}
            </div>
            <div class="flex-1">
              <p class="text-white font-semibold">{{ entry.username }}</p>
              <p class="text-white/60 text-sm">{{ entry.gamesPlayed }} games played</p>
            </div>
            <div class="text-right">
              <p class="text-2xl font-bold text-accent">{{ entry.score }}</p>
              <p class="text-white/60 text-sm">points</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const loading = ref(true)
const leaderboard = ref([
  { id: 1, username: 'QuizMaster', avatar: '🦸', score: 15420, gamesPlayed: 45 },
  { id: 2, username: 'TriviaKing', avatar: '👑', score: 12350, gamesPlayed: 38 },
  { id: 3, username: 'BrainPower', avatar: '🧠', score: 10890, gamesPlayed: 32 },
  { id: 4, username: 'SmartCookie', avatar: '🍪', score: 9540, gamesPlayed: 28 },
  { id: 5, username: 'QuickThink', avatar: '⚡', score: 8720, gamesPlayed: 25 },
])

onMounted(() => {
  // TODO: Fetch leaderboard from backend
  setTimeout(() => {
    loading.value = false
  }, 500)
})
</script>
