// The site's two typefaces, served from this site itself (never from a font
// service, so visitors' browsers make no requests anywhere else):
//   Newsreader, a serif made for reading on screens, for the AIs' words and headings.
//   Inter, a plain sans-serif, for the site's own labels and navigation.
// Both are open source (SIL Open Font License) and come from the Fontsource
// packages in package.json.

import localFont from "next/font/local";

export const serif = localFont({
  src: [
    {
      path: "../node_modules/@fontsource-variable/newsreader/files/newsreader-latin-standard-normal.woff2",
      weight: "200 800",
      style: "normal",
    },
    {
      path: "../node_modules/@fontsource-variable/newsreader/files/newsreader-latin-standard-italic.woff2",
      weight: "200 800",
      style: "italic",
    },
  ],
  variable: "--font-serif",
  display: "swap",
  // While the font loads, size the stand-in serif to match, so text doesn't jump.
  adjustFontFallback: "Times New Roman",
  fallback: ["Iowan Old Style", "Palatino Linotype", "Palatino", "Georgia", "serif"],
});

export const sans = localFont({
  src: "../node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2",
  weight: "100 900",
  style: "normal",
  variable: "--font-sans",
  display: "swap",
  fallback: ["system-ui", "-apple-system", "Segoe UI", "Roboto", "Helvetica Neue", "Arial", "sans-serif"],
});
