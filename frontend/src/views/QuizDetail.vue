<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4 max-w-4xl">
      <div class="card">
        <div v-if="quizStore.loading" class="text-center">
          Loading...
        </div>
        
        <div v-else-if="quizStore.currentQuiz">
          <!-- Quiz Header -->
          <div class="mb-6">
            <h1 class="text-4xl font-bold text-gray-800 mb-2">
              {{ quizStore.currentQuiz.title }}
            </h1>
            <p class="text-gray-600">{{ quizStore.currentQuiz.description }}</p>
            <div class="flex gap-4 mt-4">
              <span class="bg-accent/20 text-accent-dark px-4 py-1 rounded-full text-sm font-semibold">
                📂 {{ quizStore.currentQuiz.category }}
              </span>
              <span class="bg-primary/20 text-primary-dark px-4 py-1 rounded-full text-sm font-semibold">
                📝 {{ quizStore.currentQuiz.questions.length }} questions
              </span>
            </div>
          </div>

          <!-- Actions -->
          <div class="flex gap-4 mb-8">
            <button class="btn-primary flex-1">
              🎮 Start Game
            </button>
            <button class="btn-secondary flex-1">
              🔗 Share
            </button>
          </div>

          <!-- Questions List -->
          <div class="space-y-4">
            <h2 class="text-2xl font-bold text-gray-800">Questions</h2>
            
            <div
              v-for="(question, index) in quizStore.currentQuiz.questions"
              :key="question.id"
              class="bg-gray-50 p-4 rounded-xl"
            >
              <div class="flex justify-between items-start mb-2">
                <h3 class="font-semibold text-lg">
                  <span class="text-primary">{{ index + 1 }}.</span>
                  {{ question.question_text }}
                </h3>
                <span class="text-sm text-gray-500">⏱️ {{ question.time_limit }}s</span>
              </div>
              
              <div class="grid grid-cols-2 gap-2 mt-3">
                <div
                  v-for="answer in question.answers"
                  :key="answer.id"
                  :class="[
                    'p-3 rounded-lg text-sm font-medium',
                    answer.is_correct ? 'bg-green-100 text-green-700 border-2 border-green-500' : 'bg-white text-gray-600 border-2 border-gray-200'
                  ]"
                >
                  {{ answer.is_correct ? '✓ ' : '' }}{{ answer.answer_text }}
                </div>
              </div>
            </div>
          </div>
        </div>

        <div v-else class="text-center text-gray-600">
          Quiz not found
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useQuizStore } from '@/stores/quiz'

const route = useRoute()
const quizStore = useQuizStore()

onMounted(async () => {
  await quizStore.fetchQuiz(route.params.id)
})
</script>
