/** @type {import('tailwindcss').Config} */
import flattenColorPalette from "tailwindcss/lib/util/flattenColorPalette";

function addVariablesForColors({ addBase, theme }) {
  let allColors = flattenColorPalette(theme("colors"));
  let newVars = Object.fromEntries(
    Object.entries(allColors).map(([key, val]) => [`--${key}`, val])
  );
  addBase({
    ":root": newVars,
  });
}

export default {
  darkMode: "class",
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      animation: {
        aurora: "aurora 60s linear infinite",
      },
      keyframes: {
        aurora: {
          from: { backgroundPosition: "50% 50%, 50% 50%" },
          to: { backgroundPosition: "350% 50%, 350% 50%" },
        },
      },
      fontFamily: {
        heading: ["Georgia", "Times New Roman", "serif"],
        body: ["Tahoma", "Verdana", "sans-serif"],
      },
      colors: {
        lagoon: {
          50: "#edf8f7",
          100: "#cdecea",
          200: "#9ad8d5",
          300: "#68c4c0",
          400: "#3caeaa",
          500: "#208f8c",
          600: "#166f6d",
          700: "#135a58",
          800: "#124b49",
          900: "#123f3d",
        },
        sand: {
          50: "#fffaf2",
          100: "#fef0d9",
          200: "#fbe0ad",
          300: "#f6c876",
          400: "#f2ad4d",
          500: "#eb922c",
          600: "#d6741f",
          700: "#b1571b",
          800: "#8f451d",
          900: "#753a1b",
        },
      },
      boxShadow: {
        soft: "0 10px 30px -15px rgba(17, 24, 39, 0.25)",
      },
    },
  },
  plugins: [addVariablesForColors],
};
