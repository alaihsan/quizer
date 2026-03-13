<template>
  <div class="min-h-screen bg-gradient-to-br from-purple-600 via-pink-500 to-red-500">
    <!-- Hero Section -->
    <div class="container mx-auto px-4 py-20">
      <div class="text-center mb-16">
        <h1 class="text-6xl font-bold text-white mb-6 animate-bounce-slow">
          🎮 Welcome to Quizera!
        </h1>
        <p class="text-xl text-white/90 mb-8">
          The most fun way to learn and play quizzes
        </p>
        <div class="flex justify-center gap-4">
          <router-link to="/register" class="btn-primary text-lg px-8">
            🚀 Get Started
          </router-link>
          <router-link to="/quizzes" class="bg-white/20 hover:bg-white/30 text-white font-bold py-3 px-8 rounded-xl transition-all duration-200">
            🎯 Browse Quizzes
          </router-link>
        </div>
      </div>

      <!-- Features -->
      <div class="grid md:grid-cols-3 gap-8 max-w-5xl mx-auto">
        <div class="card bg-white/10 backdrop-blur-md border border-white/20 text-center">
          <div class="text-5xl mb-4">🎯</div>
          <h3 class="text-xl font-bold text-white mb-2">Create Quizzes</h3>
          <p class="text-white/80">Build engaging quizzes with multiple question types</p>
        </div>
        
        <div class="card bg-white/10 backdrop-blur-md border border-white/20 text-center">
          <div class="text-5xl mb-4">🎮</div>
          <h3 class="text-xl font-bold text-white mb-2">Live Games</h3>
          <p class="text-white/80">Play live with friends using game codes</p>
        </div>
        
        <div class="card bg-white/10 backdrop-blur-md border border-white/20 text-center">
          <div class="text-5xl mb-4">🏆</div>
          <h3 class="text-xl font-bold text-white mb-2">Leaderboards</h3>
          <p class="text-white/80">Compete and climb the rankings</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// Home page
</script>
