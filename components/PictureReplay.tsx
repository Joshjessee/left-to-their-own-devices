"use client";

// One of an AI's pictures, shown large on a build page. A drawn (SVG)
// picture also gets a "Watch it being drawn" button: the site's own replay
// tool (public/tools/replay.html) paints it again one shape at a time, in
// the order the AI's program wrote the shapes into the file. It runs in a
// sealed frame, like the AIs' pages, and the picture itself isn't changed.
//
// This page loads the picture and hands it to the frame. The frame never
// asks the site for anything itself: being sealed off, it can't show the
// site who's asking, so a private preview (which wants to know) would
// turn it away.

import { useRef, useState } from "react";
import { REPLAY_TOOL_URL } from "@/lib/paths";

type Props = {
  /** The picture, under /media. */
  src: string;
  /** True for a drawn (SVG) picture, which the replay tool can show being drawn. */
  canReplay: boolean;
  name: string;
  alt: string;
  agentName: string;
};

export function PictureReplay({ src, canReplay, name, alt, agentName }: Props) {
  // 0 shows the finished picture; changing it starts a fresh replay.
  const [run, setRun] = useState(0);
  const [svg, setSvg] = useState<string | null>(null);
  const [status, setStatus] = useState<"idle" | "loading" | "failed">("idle");
  // The replay keeps the picture's shape, measured from the picture on screen.
  const [ratio, setRatio] = useState<number | null>(null);
  const img = useRef<HTMLImageElement>(null);
  const frame = useRef<HTMLIFrameElement>(null);

  const replay = async () => {
    const el = img.current;
    if (el && el.offsetWidth > 0 && el.offsetHeight > 0) setRatio(el.offsetWidth / el.offsetHeight);
    if (svg === null) {
      setStatus("loading");
      try {
        const response = await fetch(src);
        if (!response.ok) throw new Error(String(response.status));
        setSvg(await response.text());
      } catch {
        setStatus("failed");
        return;
      }
    }
    setStatus("idle");
    setRun((r) => r + 1);
  };

  // The sealed frame has no address of its own to send to, hence "*". All
  // it receives is the picture, which is public anyway.
  const send = () => frame.current?.contentWindow?.postMessage({ type: "replay", svg }, "*");

  return (
    <figure className="picture">
      {run > 0 && svg !== null ? (
        <div className="picture-replay" style={{ aspectRatio: ratio ?? 4 / 3 }}>
          <iframe
            key={run}
            ref={frame}
            src={REPLAY_TOOL_URL}
            onLoad={send}
            title={`${alt}, being drawn`}
            sandbox="allow-scripts"
            referrerPolicy="no-referrer"
          />
        </div>
      ) : (
        <a href={src} className="picture-link">
          <img ref={img} src={src} alt={alt} decoding="async" />
        </a>
      )}
      <figcaption>
        <code>images/{name}</code>
        <span className="picture-actions">
          {canReplay && (
            <button
              type="button"
              className="button button-quiet button-small"
              onClick={replay}
              disabled={status === "loading"}
            >
              {status === "loading" ? "Loading…" : run > 0 ? "Watch again" : "Watch it being drawn"}{" "}
              <span aria-hidden="true">▶</span>
            </button>
          )}
          {run > 0 && (
            <button type="button" className="text-button" onClick={() => setRun(0)}>
              Show the finished picture
            </button>
          )}
          <a href={src}>
            Full size <span aria-hidden="true">↗</span>
          </a>
        </span>
      </figcaption>
      {status === "failed" && (
        <p className="harness-note" role="alert">
          The picture couldn’t be loaded for the replay. Try again in a moment.
        </p>
      )}
      {run > 0 && (
        <p className="harness-note">
          This replay is something the site adds, not something {agentName} made. It paints the picture one shape
          at a time, in the order {agentName}’s program wrote the shapes into the file. The picture itself is
          unchanged.
        </p>
      )}
    </figure>
  );
}
