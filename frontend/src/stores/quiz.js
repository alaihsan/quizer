import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useQuizStore = defineStore('quiz', () => {
  const quizzes = ref([])
  const currentQuiz = ref(null)
  const loading = ref(false)

  const apiUrl = 'http://localhost:8000/api/v1'

  async function fetchQuizzes(params = {}) {
    loading.value = true
    try {
      const queryParams = new URLSearchParams(params).toString()
      const response = await fetch(`${apiUrl}/quizzes?${queryParams}`)
      const data = await response.json()
      quizzes.value = data.quizzes
      return data
    } finally {
      loading.value = false
    }
  }

  async function fetchQuiz(id) {
    loading.value = true
    try {
      const response = await fetch(`${apiUrl}/quizzes/${id}`)
      const data = await response.json()
      currentQuiz.value = data
      return data
    } finally {
      loading.value = false
    }
  }

  async function createQuiz(quizData) {
    const token = localStorage.getItem('access_token')
    const response = await fetch(`${apiUrl}/quizzes`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify(quizData),
    })

    if (!response.ok) {
      const error = await response.json()
      throw new Error(error.detail || 'Failed to create quiz')
    }

    return await response.json()
  }

  async function deleteQuiz(id) {
    const token = localStorage.getItem('access_token')
    const response = await fetch(`${apiUrl}/quizzes/${id}`, {
      method: 'DELETE',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    })

    if (!response.ok) {
      throw new Error('Failed to delete quiz')
    }

    quizzes.value = quizzes.value.filter(q => q.id !== id)
  }

  return {
    quizzes,
    currentQuiz,
    loading,
    fetchQuizzes,
    fetchQuiz,
    createQuiz,
    deleteQuiz,
  }
})
