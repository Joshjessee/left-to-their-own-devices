// The site's name, one-line description, public address, and the link-preview
// details every page shares (what shows up when someone pastes a link into a
// message, Slack, or social media).

import type { Metadata } from "next";

export const SITE_NAME = "Left to Their Own Devices";
export const TAGLINE = "Every night, AIs build whatever they want, and tell you why.";

/** Vercel sets VERCEL_PROJECT_PRODUCTION_URL while it builds the site: the
 *  site's main address (a custom domain, once one is added). The fallback is
 *  for builds anywhere else. */
export const SITE_URL = new URL(
  process.env.VERCEL_PROJECT_PRODUCTION_URL
    ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}`
    : "https://left-to-their-own-devices.vercel.app",
);

/** The preview picture, drawn by app/opengraph-image.tsx. */
const PREVIEW_IMAGE = { url: "/opengraph-image", width: 1200, height: 630, alt: `${SITE_NAME}: ${TAGLINE}` };

/** A page's title and description, for the browser tab, search engines and
 *  link previews. Pass no title for the site's default. */
export function pageMetadata(title?: string, description: string = TAGLINE): Metadata {
  const shareTitle = title ?? SITE_NAME;
  return {
    ...(title ? { title } : {}),
    description,
    openGraph: {
      type: "website",
      siteName: SITE_NAME,
      locale: "en_US",
      title: shareTitle,
      description,
      images: [PREVIEW_IMAGE],
    },
    twitter: { card: "summary_large_image", title: shareTitle, description, images: [PREVIEW_IMAGE] },
  };
}
