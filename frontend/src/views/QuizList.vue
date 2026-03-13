<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4">
      <!-- Header -->
      <div class="flex justify-between items-center mb-8">
        <h1 class="text-4xl font-bold text-white">🎯 Browse Quizzes</h1>
        <input
          v-model="searchQuery"
          @input="handleSearch"
          type="text"
          placeholder="Search quizzes..."
          class="px-4 py-2 rounded-xl bg-white/20 backdrop-blur-md border border-white/30 text-white placeholder-white/60 outline-none focus:bg-white/30"
        />
      </div>

      <!-- Quiz Grid -->
      <div v-if="quizStore.loading" class="text-center text-white text-xl">
        Loading...
      </div>

      <div v-else-if="quizStore.quizzes.length === 0" class="text-center text-white">
        <p class="text-2xl">📭 No quizzes found</p>
      </div>

      <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div
          v-for="quiz in quizStore.quizzes"
          :key="quiz.id"
          class="card bg-white/10 backdrop-blur-md border border-white/20 hover:bg-white/20 transition cursor-pointer"
          @click="goToQuiz(quiz.id)"
        >
          <h3 class="text-xl font-bold text-white mb-2">{{ quiz.title }}</h3>
          <p class="text-white/80 text-sm mb-4 line-clamp-2">{{ quiz.description || 'No description' }}</p>
          <div class="flex justify-between items-center">
            <span class="bg-accent/80 text-white text-xs px-3 py-1 rounded-full">
              {{ quiz.category }}
            </span>
            <span class="text-white/60 text-sm">{{ quiz.questions_count }} questions</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useQuizStore } from '@/stores/quiz'

const router = useRouter()
const quizStore = useQuizStore()
const searchQuery = ref('')

onMounted(async () => {
  await quizStore.fetchQuizzes()
})

const handleSearch = () => {
  // Implement search debounce if needed
}

const goToQuiz = (id) => {
  router.push(`/quizzes/${id}`)
}
</script>

<style scoped>
.line-clamp-2 {
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
