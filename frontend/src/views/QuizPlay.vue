<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4 max-w-3xl">
      <div class="card">
        <div v-if="loading" class="text-center py-12">
          <div class="text-2xl text-gray-600">Loading quiz...</div>
        </div>

        <div v-else-if="quiz">
          <!-- Quiz Header -->
          <div class="mb-6 pb-4 border-b border-gray-200">
            <h1 class="text-3xl font-bold text-gray-800 mb-2">
              {{ quiz.title }}
            </h1>
            <div class="flex justify-between items-center">
              <span class="bg-accent/20 text-accent-dark px-3 py-1 rounded-full text-sm font-semibold">
                📂 {{ quiz.category }}
              </span>
              <span class="text-gray-600">
                Question {{ currentQuestionIndex + 1 }} of {{ quiz.questions.length }}
              </span>
            </div>
          </div>

          <!-- Progress Bar -->
          <div class="mb-6">
            <div class="w-full bg-gray-200 rounded-full h-2">
              <div
                class="bg-primary h-2 rounded-full transition-all duration-300"
                :style="{ width: progressPercentage + '%' }"
              ></div>
            </div>
          </div>

          <!-- Question Card -->
          <div v-if="currentQuestion" class="mb-8">
            <div class="flex justify-between items-start mb-4">
              <h2 class="text-xl font-semibold text-gray-800">
                {{ currentQuestion.question_text }}
              </h2>
              <div class="flex items-center gap-2">
                <span :class="[
                  'px-3 py-1 rounded-full text-sm font-bold',
                  timeLeft <= 5 ? 'bg-red-100 text-red-700' : 'bg-blue-100 text-blue-700'
                ]">
                  ⏱️ {{ timeLeft }}s
                </span>
              </div>
            </div>

            <!-- Answer Options -->
            <div class="grid grid-cols-1 gap-3">
              <button
                v-for="(answer, index) in currentQuestion.answers"
                :key="answer.id"
                @click="selectAnswer(answer)"
                :disabled="hasSelected"
                :class="[
                  'p-4 rounded-xl text-left font-medium transition-all duration-200 border-2',
                  getAnswerClass(answer)
                ]"
              >
                <span class="mr-3 font-bold">{{ String.fromCharCode(65 + index) }}.</span>
                {{ answer.answer_text }}
              </button>
            </div>
          </div>

          <!-- Feedback & Next Button -->
          <div v-if="hasSelected" class="mt-6">
            <div :class="[
              'p-4 rounded-xl mb-4 text-center font-semibold',
              selectedAnswer?.is_correct ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
            ]">
              {{ selectedAnswer?.is_correct ? '✓ Correct!' : '✗ Incorrect!' }}
            </div>

            <button
              @click="nextQuestion"
              class="btn-primary w-full"
            >
              {{ isLastQuestion ? 'Finish Quiz' : 'Next Question →' }}
            </button>
          </div>
        </div>

        <!-- Results Screen -->
        <div v-if="showResults" class="text-center py-8">
          <div class="mb-6">
            <div class="text-6xl mb-4">🎉</div>
            <h2 class="text-3xl font-bold text-gray-800 mb-2">Quiz Complete!</h2>
            <p class="text-gray-600">Here's how you did:</p>
          </div>

          <div class="bg-gray-50 rounded-xl p-6 mb-6">
            <div class="text-5xl font-bold text-primary mb-2">
              {{ score }} / {{ quiz?.questions.length }}
            </div>
            <p class="text-gray-600">
              {{ Math.round((score / quiz?.questions.length) * 100) }}% correct
            </p>
          </div>

          <div class="flex gap-4">
            <button @click="restartQuiz" class="btn-secondary flex-1">
              🔄 Play Again
            </button>
            <button @click="goHome" class="btn-primary flex-1">
              🏠 Home
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useQuizStore } from '@/stores/quiz'

const route = useRoute()
const router = useRouter()
const quizStore = useQuizStore()

const quiz = ref(null)
const currentQuestionIndex = ref(0)
const selectedAnswer = ref(null)
const hasSelected = ref(false)
const score = ref(0)
const showResults = ref(false)
const loading = ref(true)
const timeLeft = ref(0)
let timerInterval = null

const currentQuestion = computed(() => {
  return quiz.value?.questions[currentQuestionIndex.value]
})

const isLastQuestion = computed(() => {
  return currentQuestionIndex.value === quiz.value?.questions.length - 1
})

const progressPercentage = computed(() => {
  if (!quiz.value) return 0
  return ((currentQuestionIndex.value + 1) / quiz.value.questions.length) * 100
})

const getAnswerClass = (answer) => {
  if (!hasSelected.value) {
    return 'bg-white text-gray-700 border-gray-200 hover:border-primary hover:bg-primary/5 cursor-pointer'
  }
  
  if (answer.is_correct) {
    return 'bg-green-100 text-green-700 border-green-500'
  }
  
  if (answer.id === selectedAnswer.value?.id && !answer.is_correct) {
    return 'bg-red-100 text-red-700 border-red-500'
  }
  
  return 'bg-white text-gray-400 border-gray-200'
}

const startTimer = () => {
  if (!currentQuestion.value) return
  
  timeLeft.value = currentQuestion.value.time_limit || 30
  
  if (timerInterval) clearInterval(timerInterval)
  
  timerInterval = setInterval(() => {
    timeLeft.value--
    
    if (timeLeft.value <= 0) {
      clearInterval(timerInterval)
      autoSelectAnswer()
    }
  }, 1000)
}

const selectAnswer = (answer) => {
  if (hasSelected.value) return
  
  selectedAnswer.value = answer
  hasSelected.value = true
  
  if (answer.is_correct) {
    score.value++
  }
  
  clearInterval(timerInterval)
}

const autoSelectAnswer = () => {
  if (hasSelected.value) return
  
  hasSelected.value = true
  selectedAnswer.value = null
}

const nextQuestion = () => {
  if (isLastQuestion.value) {
    showResults.value = true
  } else {
    currentQuestionIndex.value++
    hasSelected.value = false
    selectedAnswer.value = null
    startTimer()
  }
}

const restartQuiz = () => {
  currentQuestionIndex.value = 0
  selectedAnswer.value = null
  hasSelected.value = false
  score.value = 0
  showResults.value = false
  startTimer()
}

const goHome = () => {
  router.push('/')
}

onMounted(async () => {
  try {
    await quizStore.fetchQuiz(route.params.id)
    quiz.value = quizStore.currentQuiz
    
    if (quiz.value && quiz.value.questions.length > 0) {
      startTimer()
    }
  } catch (error) {
    console.error('Failed to load quiz:', error)
  } finally {
    loading.value = false
  }
})

onUnmounted(() => {
  if (timerInterval) {
    clearInterval(timerInterval)
  }
})
</script>
