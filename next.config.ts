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
    "/**": ["entries/**", "public/media/**"],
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
    ];
  },
};

export default nextConfig;
