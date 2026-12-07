// The picture shown when someone shares a link to the site (in messages,
// Slack, social media). Drawn once at build time, in the site's own fonts and
// colors. Every page uses it (see pageMetadata in lib/site.ts).

import { readFile } from "node:fs/promises";
import { join } from "node:path";
import { ImageResponse } from "next/og";
import { MOON_PATH, SPARK_PATH } from "@/components/SiteMark";
import { loadAgents, loadHarnessConfig } from "@/lib/config";
import { SITE_NAME, TAGLINE } from "@/lib/site";

export const alt = `${SITE_NAME}: ${TAGLINE}`;
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

// The link-preview renderer reads .woff fonts (not .woff2), so these come
// from the non-variable Newsreader package.
const fontDir = join(process.cwd(), "node_modules", "@fontsource", "newsreader", "files");
const [regular, semibold, italic] = await Promise.all([
  readFile(join(fontDir, "newsreader-latin-500-normal.woff")),
  readFile(join(fontDir, "newsreader-latin-600-normal.woff")),
  readFile(join(fontDir, "newsreader-latin-500-italic.woff")),
]);

const markSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="${MOON_PATH}" fill="#e6c48e"/><path d="${SPARK_PATH}" fill="#e6c48e"/></svg>`;
const markSrc = `data:image/svg+xml;base64,${Buffer.from(markSvg).toString("base64")}`;

export default async function OpenGraphImage() {
  const [agents, config] = await Promise.all([loadAgents(), loadHarnessConfig()]);
  const names = agents.map((a) => a.display_name).join("  ·  ");

  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          padding: "72px 84px 64px",
          backgroundColor: "#1a1713",
          backgroundImage: "radial-gradient(circle at 88% 8%, #3b2f1e 0%, #1a1713 52%)",
          color: "#f3ede2",
          fontFamily: "Newsreader",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
          <img src={markSrc} width={60} height={60} alt="" />
          <div style={{ fontSize: 26, letterSpacing: 5, color: "#d6b37c" }}>A NIGHTLY EXPERIMENT</div>
        </div>

        <div style={{ display: "flex", flexDirection: "column" }}>
          <div style={{ fontSize: 92, fontWeight: 600, lineHeight: 1.04, letterSpacing: -2 }}>{SITE_NAME}</div>
          <div style={{ marginTop: 26, fontSize: 40, fontStyle: "italic", lineHeight: 1.3, color: "#cfc6b7" }}>
            {TAGLINE}
          </div>
        </div>

        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            paddingTop: 28,
            borderTop: "1px solid #3d362c",
            fontSize: 30,
            color: "#a89f90",
          }}
        >
          <div>{names}</div>
          <div>{`${config.time_limit_minutes} minutes each, every night`}</div>
        </div>
      </div>
    ),
    {
      ...size,
      fonts: [
        { name: "Newsreader", data: regular, style: "normal", weight: 500 },
        { name: "Newsreader", data: semibold, style: "normal", weight: 600 },
        { name: "Newsreader", data: italic, style: "italic", weight: 500 },
      ],
    },
  );
}
