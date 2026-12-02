import type { Config } from "tailwindcss";
import { brandColors, brandFontFamily, brandRadius } from "./lib/brand-tokens";

// Colour, type and radius values come from brand/tokens.json via
// brand/build.py -> lib/brand-tokens.ts. Do not add a hex literal here:
// a value that is not a token is a defect (brand/kernel.md, TRACE).
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: { ...brandColors },
      fontFamily: { ...brandFontFamily },
      borderRadius: {
        none: brandRadius.none,
        sm: brandRadius.sm,
        md: brandRadius.md,
        card: brandRadius.card,
        pill: brandRadius.pill,
      },
      letterSpacing: {
        label: "0.25em",
      },
      lineHeight: {
        body: "1.75",
      },
    },
  },
  plugins: [],
};
export default config;
