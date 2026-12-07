// The icon an iPhone or iPad shows when someone adds the site to their home
// screen. Drawn at build time from the site's mark (components/SiteMark.tsx).

import { ImageResponse } from "next/og";
import { MOON_PATH, SPARK_PATH } from "@/components/SiteMark";

export const size = { width: 180, height: 180 };
export const contentType = "image/png";

const markSvg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><path d="${MOON_PATH}" fill="#e6c48e"/><path d="${SPARK_PATH}" fill="#e6c48e"/></svg>`;

export default function AppleIcon() {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          background: "#1f1c18",
        }}
      >
        <img src={`data:image/svg+xml;base64,${Buffer.from(markSvg).toString("base64")}`} width={112} height={112} alt="" />
      </div>
    ),
    size,
  );
}
