<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500 py-8">
    <div class="container mx-auto px-4 max-w-3xl">
      <div class="card">
        <h1 class="text-3xl font-bold mb-6">➕ Create New Quiz</h1>

        <form @submit.prevent="handleSubmit" class="space-y-6">
          <div>
            <label class="block text-gray-700 font-semibold mb-2">Quiz Title *</label>
            <input
              v-model="quiz.title"
              type="text"
              required
              class="input-field"
              placeholder="Enter quiz title"
            />
          </div>

          <div>
            <label class="block text-gray-700 font-semibold mb-2">Description</label>
            <textarea
              v-model="quiz.description"
              rows="3"
              class="input-field"
              placeholder="Describe your quiz"
            ></textarea>
          </div>

          <div>
            <label class="block text-gray-700 font-semibold mb-2">Category</label>
            <select v-model="quiz.category" class="input-field">
              <option value="General">General</option>
              <option value="Science">Science</option>
              <option value="History">History</option>
              <option value="Geography">Geography</option>
              <option value="Entertainment">Entertainment</option>
              <option value="Sports">Sports</option>
              <option value="Technology">Technology</option>
            </select>
          </div>

          <div class="flex items-center gap-2">
            <input v-model="quiz.is_public" type="checkbox" id="public" class="w-4 h-4" />
            <label for="public" class="text-gray-700">Make quiz public</label>
          </div>

          <!-- Questions Editor -->
          <div class="border-t pt-6">
            <h2 class="text-xl font-bold mb-4">Questions</h2>
            
            <div v-for="(question, index) in quiz.questions" :key="index" class="bg-gray-50 p-4 rounded-xl mb-4">
              <div class="flex justify-between items-center mb-3">
                <h3 class="font-semibold">Question {{ index + 1 }}</h3>
                <button
                  type="button"
                  @click="removeQuestion(index)"
                  class="text-red-500 hover:text-red-700"
                >
                  🗑️ Remove
                </button>
              </div>

              <div class="space-y-3">
                <input
                  v-model="question.question_text"
                  type="text"
                  placeholder="Enter question"
                  class="input-field"
                  required
                />

                <div class="grid grid-cols-2 gap-2">
                  <input
                    v-model="question.time_limit"
                    type="number"
                    placeholder="Time (seconds)"
                    class="input-field"
                    min="10"
                    max="300"
                  />
                  <input
                    v-model="question.points"
                    type="number"
                    placeholder="Points"
                    class="input-field"
                    min="10"
                  />
                </div>

                <!-- Answers -->
                <div class="space-y-2">
                  <p class="font-semibold text-sm">Answers (mark correct with ✓)</p>
                  <div v-for="(answer, aIndex) in question.answers" :key="aIndex" class="flex gap-2">
                    <input
                      v-model="answer.answer_text"
                      type="text"
                      placeholder="Answer"
                      class="input-field flex-1"
                      required
                    />
                    <input
                      v-model="answer.is_correct"
                      type="checkbox"
                      class="w-10 h-10 mt-2"
                      @change="ensureSingleCorrect(question, aIndex)"
                    />
                    <button
                      type="button"
                      @click="removeAnswer(question, aIndex)"
                      class="text-red-500 px-2"
                    >
                      ✕
                    </button>
                  </div>
                  <button
                    type="button"
                    @click="addAnswer(question)"
                    class="text-primary hover:text-primary-dark text-sm"
                  >
                    + Add Answer
                  </button>
                </div>
              </div>
            </div>

            <button
              type="button"
              @click="addQuestion"
              class="btn-accent w-full"
            >
              + Add Question
            </button>
          </div>

          <div v-if="error" class="bg-red-50 text-red-600 p-3 rounded-xl">
            {{ error }}
          </div>

          <button type="submit" :disabled="loading" class="btn-primary w-full">
            {{ loading ? 'Creating...' : 'Create Quiz' }}
          </button>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useQuizStore } from '@/stores/quiz'

const router = useRouter()
const quizStore = useQuizStore()

const quiz = ref({
  title: '',
  description: '',
  category: 'General',
  is_public: true,
  questions: [],
})

const error = ref('')
const loading = ref(false)

const addQuestion = () => {
  quiz.value.questions.push({
    question_text: '',
    question_type: 'multiple_choice',
    time_limit: 30,
    points: 100,
    image_url: '',
    order: quiz.value.questions.length,
    answers: [],
  })
}

const removeQuestion = (index) => {
  quiz.value.questions.splice(index, 1)
}

const addAnswer = (question) => {
  question.answers.push({
    answer_text: '',
    is_correct: false,
    order: question.answers.length,
  })
}

const removeAnswer = (question, index) => {
  question.answers.splice(index, 1)
}

const ensureSingleCorrect = (question, currentIndex) => {
  question.answers.forEach((answer, index) => {
    if (index !== currentIndex) {
      answer.is_correct = false
    }
  })
}

const handleSubmit = async () => {
  error.value = ''
  
  // Validate at least one question
  if (quiz.value.questions.length === 0) {
    error.value = 'Please add at least one question'
    return
  }
  
  // Validate each question has answers
  for (const q of quiz.value.questions) {
    if (q.answers.length === 0) {
      error.value = 'Each question must have at least one answer'
      return
    }
    if (!q.answers.some(a => a.is_correct)) {
      error.value = 'Each question must have one correct answer'
      return
    }
  }

  loading.value = true
  try {
    const created = await quizStore.createQuiz(quiz.value)
    router.push(`/quizzes/${created.id}`)
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>
