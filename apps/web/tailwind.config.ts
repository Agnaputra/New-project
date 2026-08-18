import type { Config } from "tailwindcss";
export default {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: { extend: { colors: { roastery: { dark: "#162638", charcoal: "#26313B", caramel: "#76C6C6", amber: "#A9D8D6", cream: "#F7F6F0", card: "#FFFFFF", sage: "#9F2036", muted: "#60758A", rule: "#AFC2CC" } }, fontFamily: { display: ["var(--font-display)"], sans: ["var(--font-sans)"], mono: ["var(--font-mono)"] } } },
  plugins: []
} satisfies Config;
