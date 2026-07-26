/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      colors: {
        cream: {
          50: "#FFFBF3",
          100: "#FDF3E1",
        },
        forest: {
          900: "#1B3A2B",
          800: "#234C38",
          700: "#2E6349",
          600: "#3B7D5C",
        },
        citrus: {
          500: "#F0954B",
          400: "#F5AC6E",
        },
        berry: {
          500: "#C24B5B",
        },
      },
      fontFamily: {
        display: ["'Fraunces'", "serif"],
        body: ["'Inter'", "sans-serif"],
      },
    },
  },
  plugins: [],
};
