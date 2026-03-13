<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 flex items-center justify-center p-4">
    <div class="card w-full max-w-lg text-center">
      <div v-if="gameState === 'waiting'">
        <div class="text-6xl mb-4">⏳</div>
        <h1 class="text-3xl font-bold mb-4 text-white">Waiting for Host</h1>
        <p class="text-white/80 mb-8">The game will start soon...</p>
        
        <div class="bg-white/10 rounded-xl p-4">
          <p class="text-white text-sm mb-2">Game Code</p>
          <p class="text-4xl font-bold text-accent tracking-widest">{{ gameCode }}</p>
        </div>
      </div>

      <div v-else-if="gameState === 'playing'">
        <div class="text-6xl mb-4">🎮</div>
        <h1 class="text-3xl font-bold mb-4 text-white">Question {{ currentQuestion }}</h1>
        <p class="text-white/80 mb-8">{{ questionText }}</p>
        
        <div class="grid grid-cols-2 gap-4">
          <button
            v-for="(answer, index) in answers"
            :key="index"
            @click="selectAnswer(index)"
            class="btn-primary"
          >
            {{ answer }}
          </button>
        </div>
      </div>

      <div v-else-if="gameState === 'finished'">
        <div class="text-6xl mb-4">🏆</div>
        <h1 class="text-3xl font-bold mb-4 text-white">Game Over!</h1>
        <p class="text-white/80 mb-4">Your Score</p>
        <p class="text-6xl font-bold text-accent mb-8">{{ score }}</p>
        
        <button @click="router.push('/dashboard')" class="btn-primary">
          Back to Dashboard
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const gameCode = ref(route.params.code)
const gameState = ref('waiting') // waiting, playing, finished
const currentQuestion = ref(1)
const questionText = ref('')
const answers = ref([])
const score = ref(0)

// Simulate game flow
onMounted(() => {
  setTimeout(() => {
    gameState.value = 'playing'
    loadQuestion()
  }, 3000)
})

const loadQuestion = () => {
  // TODO: Load question from backend via WebSocket
  questionText.value = 'What is the capital of France?'
  answers.value = ['Paris', 'London', 'Berlin', 'Madrid']
}

const selectAnswer = (index) => {
  // TODO: Send answer to backend
  currentQuestion.value++
  if (currentQuestion.value > 5) {
    gameState.value = 'finished'
    score.value = Math.floor(Math.random() * 500) + 400
  } else {
    loadQuestion()
  }
}
</script>
