<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4">
      <!-- Header -->
      <div class="flex justify-between items-center mb-8">
        <h1 class="text-4xl font-bold text-white">📚 My Quizzes</h1>
        <router-link to="/quizzes/create" class="btn-accent">
          ➕ Create Quiz
        </router-link>
      </div>

      <!-- Quiz List -->
      <div v-if="quizStore.loading" class="text-center text-white text-xl">
        Loading...
      </div>

      <div v-else-if="quizStore.quizzes.length === 0" class="text-center text-white">
        <p class="text-2xl mb-4">🎯 No quizzes yet!</p>
        <p>Create your first quiz to get started</p>
      </div>

      <div v-else class="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div
          v-for="quiz in quizStore.quizzes"
          :key="quiz.id"
          class="card bg-white/10 backdrop-blur-md border border-white/20"
        >
          <h3 class="text-xl font-bold text-white mb-2">{{ quiz.title }}</h3>
          <p class="text-white/80 text-sm mb-4">{{ quiz.description || 'No description' }}</p>
          <div class="flex justify-between items-center">
            <span class="text-white/60 text-sm">📝 {{ quiz.questions_count }} questions</span>
            <div class="flex gap-2">
              <router-link
                :to="`/quizzes/${quiz.id}`"
                class="bg-white/20 hover:bg-white/30 text-white text-sm py-2 px-4 rounded-lg transition"
              >
                View
              </router-link>
              <button
                @click="handleDelete(quiz.id)"
                class="bg-red-500/80 hover:bg-red-500 text-white text-sm py-2 px-4 rounded-lg transition"
              >
                Delete
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useQuizStore } from '@/stores/quiz'
import { useRouter } from 'vue-router'

const quizStore = useQuizStore()
const router = useRouter()

onMounted(async () => {
  await quizStore.fetchQuizzes()
})

const handleDelete = async (id) => {
  if (confirm('Are you sure you want to delete this quiz?')) {
    await quizStore.deleteQuiz(id)
  }
}
</script>
