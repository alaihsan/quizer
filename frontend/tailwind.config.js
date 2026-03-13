/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#5B5FC7',
          light: '#7B7ED8',
          dark: '#4A4D9E',
        },
        secondary: {
          DEFAULT: '#FF6B6B',
          light: '#FF8E8E',
          dark: '#E55A5A',
        },
        accent: {
          DEFAULT: '#4ECDC4',
          light: '#6EDBD4',
          dark: '#3DBDB5',
        },
        success: '#2ECC71',
        warning: '#F9CA24',
        background: '#F8F9FA',
      },
      fontFamily: {
        sans: ['Nunito', 'Poppins', 'sans-serif'],
        display: ['Poppins', 'sans-serif'],
      },
      borderRadius: {
        'xl': '1rem',
        '2xl': '1.5rem',
        '3xl': '2rem',
      },
      animation: {
        'bounce-slow': 'bounce 2s infinite',
        'pulse-fast': 'pulse 1s infinite',
        'wiggle': 'wiggle 0.5s ease-in-out',
      },
      keyframes: {
        wiggle: {
          '0%, 100%': { transform: 'rotate(-3deg)' },
          '50%': { transform: 'rotate(3deg)' },
        },
      },
    },
  },
  plugins: [],
}
