"use client";

// One of an AI's pictures, shown large on a build page. A drawn (SVG)
// picture also gets a "Watch it being drawn" button: the site's own replay
// tool (public/tools/replay.html) paints it again one shape at a time, in
// the order the AI's program wrote the shapes into the file. It runs in a
// sealed frame, like the AIs' pages, and the picture itself isn't changed.

import { useRef, useState } from "react";

type Props = {
  /** The picture, under /media. */
  src: string;
  /** The replay tool set to this picture, or null if it can't be replayed. */
  replaySrc: string | null;
  name: string;
  alt: string;
  agentName: string;
};

export function PictureReplay({ src, replaySrc, name, alt, agentName }: Props) {
  // 0 shows the finished picture; changing it starts a fresh replay.
  const [run, setRun] = useState(0);
  // The replay keeps the picture's shape, measured from the picture on screen.
  const [ratio, setRatio] = useState<number | null>(null);
  const img = useRef<HTMLImageElement>(null);

  const replay = () => {
    const el = img.current;
    if (el && el.offsetWidth > 0 && el.offsetHeight > 0) setRatio(el.offsetWidth / el.offsetHeight);
    setRun((r) => r + 1);
  };

  return (
    <figure className="picture">
      {run > 0 && replaySrc ? (
        <div className="picture-replay" style={{ aspectRatio: ratio ?? 4 / 3 }}>
          <iframe
            key={run}
            src={replaySrc}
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
          {replaySrc && (
            <button type="button" className="button button-quiet button-small" onClick={replay}>
              {run > 0 ? "Watch again" : "Watch it being drawn"} <span aria-hidden="true">▶</span>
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
