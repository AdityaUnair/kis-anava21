/** @type {import('tailwindcss').Config} */
export default {
  darkMode: 'class',
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      fontFamily: {
        serif: ['"Instrument Serif"', 'Georgia', 'serif'],
        sans: ['"Plus Jakarta Sans"', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'monospace'],
      },
      colors: {
        terracotta: {
          50: '#fdf4f2',
          100: '#fbe6e1',
          500: '#c85a3a',
          600: '#b34628',
          700: '#94371e',
        },
        senja: {
          50: '#f7f5f2',
          100: '#ede9e2',
          900: '#111827',
          950: '#0b0f17',
        },
      },
    },
  },
  plugins: [],
};
