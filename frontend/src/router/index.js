import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/Home.vue'),
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('@/views/Register.vue'),
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/Dashboard.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/quizzes',
    name: 'QuizList',
    component: () => import('@/views/QuizList.vue'),
  },
  {
    path: '/quizzes/create',
    name: 'QuizCreate',
    component: () => import('@/views/QuizCreate.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/quizzes/:id',
    name: 'QuizDetail',
    component: () => import('@/views/QuizDetail.vue'),
  },
  {
    path: '/quizzes/:id/play',
    name: 'QuizPlay',
    component: () => import('@/views/QuizPlay.vue'),
  },
  {
    path: '/game/join',
    name: 'GameJoin',
    component: () => import('@/views/GameJoin.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/game/:code',
    name: 'GameLive',
    component: () => import('@/views/GameLive.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/Profile.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/leaderboard',
    name: 'Leaderboard',
    component: () => import('@/views/Leaderboard.vue'),
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// Navigation guard
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('access_token')
  
  if (to.meta.requiresAuth && !isAuthenticated) {
    next({ name: 'Login' })
  } else {
    next()
  }
})

export default router
