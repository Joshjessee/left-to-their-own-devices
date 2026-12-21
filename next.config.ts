import type { NextConfig } from "next";

const isProd = process.env.NODE_ENV === "production";

// Pages: only this site's own scripts, styles and images may load.
// (Next.js needs 'unsafe-inline' for its own bootstrap scripts on static pages.
// Entries are rendered as markdown without raw HTML, so no AI-written HTML
// ever reaches the page. Vercel Web Analytics is served from this site's own
// /_vercel/insights address, so 'self' already covers it.)
const pageCsp = [
  "default-src 'self'",
  "script-src 'self' 'unsafe-inline'",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data:",
  "font-src 'self'",
  "connect-src 'self'",
  "object-src 'none'",
  "base-uri 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
].join("; ");

// Files the AIs made (images, raw logs) are served from /media. If someone
// opens one directly, the browser treats it as inert: no scripts, no
// requests elsewhere. This matters for SVG images, which can contain code.
const mediaCsp =
  "default-src 'none'; img-src 'self' data:; style-src 'unsafe-inline'; sandbox";

// Web pages the AIs built (copied to /play by scripts/copy-media.mjs), and the
// site's own picture-replay tool (/tools). These are the only places where
// scripts run that this site didn't write, and only after a visitor presses
// Start on a build page. The policy seals each page off, even if someone
// opens it directly:
// - "sandbox allow-scripts": it runs as if from a nameless site of its own,
//   so it can't read or change this site's pages or anything it stores. It
//   can't open new windows, submit forms or show pop-up dialogs.
// - It may only load files from this site, so it can't fetch anything from,
//   or send anything to, anywhere else on the internet.
// - Only this site's own pages may show it in a frame.
const playCsp = [
  "sandbox allow-scripts",
  "default-src 'none'",
  "script-src 'self' 'unsafe-inline'",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob:",
  "media-src 'self' data: blob:",
  "font-src 'self' data:",
  "connect-src 'self'",
  "frame-ancestors 'self'",
  "form-action 'none'",
  "base-uri 'none'",
].join("; ");

const playHeaders = [
  { key: "Content-Security-Policy", value: playCsp },
  { key: "X-Frame-Options", value: "SAMEORIGIN" },
  // A sealed page counts as a different site, so this lets it load its own
  // files (like Gemini's signals.json). Everything here is public anyway.
  { key: "Access-Control-Allow-Origin", value: "*" },
  // Search engines should send people to the build page, not the bare file.
  { key: "X-Robots-Tag", value: "noindex" },
];

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
  // The site's content only changes when a new night is merged, and every
  // merge triggers a full rebuild on Vercel. So cached pages should never
  // refresh themselves in between. (A server-side refresh could also run
  // without the entries/ folder present and show an empty site.)
  // This redefines the "default" profile that every "use cache" in lib/ uses.
  cacheLife: {
    default: {
      stale: 60 * 60, // browsers may reuse a page for an hour
      revalidate: 60 * 60 * 24 * 365, // effectively never: one year
      expire: 60 * 60 * 24 * 365 * 10,
    },
  },
  // Every real page is pre-built, so server code never needs entries/.
  // Leaving it out keeps Vercel's server bundle small as the logs pile up.
  // (An unknown address then simply finds nothing and shows "not found".)
  outputFileTracingExcludes: {
    "/**": ["entries/**", "public/media/**", "public/play/**"],
  },
  poweredByHeader: false,
  async headers() {
    return [
      {
        source: "/:path*",
        headers: [
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "X-Frame-Options", value: "DENY" },
          {
            key: "Permissions-Policy",
            value: "camera=(), microphone=(), geolocation=(), browsing-topics=()",
          },
          // The dev server needs eval for hot reloading, so the strict
          // policy only applies to real (production) builds.
          ...(isProd ? [{ key: "Content-Security-Policy", value: pageCsp }] : []),
        ],
      },
      {
        // Must come last so it overrides the page policy above.
        source: "/media/:path*",
        headers: [{ key: "Content-Security-Policy", value: mediaCsp }],
      },
      {
        source: "/media/:date/:agent/log.jsonl",
        headers: [{ key: "Content-Type", value: "text/plain; charset=utf-8" }],
      },
      {
        // So the replay tool (sealed off, so it counts as another site) can
        // read the pictures it replays. They're public anyway.
        source: "/media/:date/:agent/images/:file",
        headers: [{ key: "Access-Control-Allow-Origin", value: "*" }],
      },
      // These two must come after the site-wide rule, which they override.
      { source: "/play/:path*", headers: playHeaders },
      { source: "/tools/:path*", headers: playHeaders },
    ];
  },
};

export default nextConfig;
