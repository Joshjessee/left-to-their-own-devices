"use client";

// Runs a web page an AI built, on that night's build page.
//
// Nothing runs until the visitor presses Start. Then the page runs in a
// sealed frame: sandbox="allow-scripts" (and never "allow-same-origin")
// treats it as a nameless site of its own, so it can't reach into this site,
// and the headers on /play (next.config.ts) stop it loading anything from,
// or sending anything to, the rest of the internet. The same headers apply
// if it's opened in its own tab.

import Link from "next/link";
import { useEffect, useRef, useState } from "react";

export type PlayerPage = {
  path: string;
  title: string | null;
  /** Where the copy that runs is served (under /play). */
  url: string;
  /** The page's code in the site's file viewer. */
  codeUrl: string;
  /** Made or changed that night (otherwise left over from an earlier night). */
  tonight: boolean;
};

type Props = {
  agentName: string;
  pages: PlayerPage[];
};

const nameOf = (p: PlayerPage) => p.title ?? p.path;

export function BuildPlayer({ agentName, pages }: Props) {
  const [current, setCurrent] = useState(0);
  const [started, setStarted] = useState(false);
  // Changing this starts the page again from the beginning.
  const [run, setRun] = useState(0);
  const stage = useRef<HTMLDivElement>(null);
  const wasFullScreen = useRef(false);

  // Many pages measure the window once, when they start. So when the frame
  // goes in or out of full screen, start the page again at its new size.
  useEffect(() => {
    const onChange = () => {
      const isFullScreen = document.fullscreenElement !== null && document.fullscreenElement === stage.current;
      if (isFullScreen === wasFullScreen.current) return;
      wasFullScreen.current = isFullScreen;
      setStarted(true);
      setRun((r) => r + 1);
    };
    document.addEventListener("fullscreenchange", onChange);
    return () => document.removeEventListener("fullscreenchange", onChange);
  }, []);

  const page = pages[current];
  if (!page) return null;

  const open = (i: number) => {
    setCurrent(i);
    setStarted(true);
    setRun((r) => r + 1);
    stage.current?.scrollIntoView({ block: "nearest", behavior: "smooth" });
  };
  const fullScreen = () => {
    setStarted(true);
    stage.current?.requestFullscreen?.().catch(() => {});
  };

  const list = (items: { p: PlayerPage; i: number }[]) => (
    <ul className="player-list">
      {items.map(({ p, i }) => (
        <li key={p.path}>
          <button type="button" onClick={() => open(i)} aria-current={i === current ? "true" : undefined}>
            <span className="player-list-title">{nameOf(p)}</span>
            {p.title && <code>{p.path}</code>}
          </button>
        </li>
      ))}
    </ul>
  );
  const indexed = pages.map((p, i) => ({ p, i }));
  const alsoTonight = indexed.filter(({ p }) => p.tonight);
  const earlier = indexed.filter(({ p }) => !p.tonight);

  return (
    <div className="player">
      <div className="player-stage" ref={stage}>
        {started ? (
          <iframe
            key={`${page.url}|${run}`}
            src={page.url}
            title={`${agentName}’s page: ${nameOf(page)}`}
            sandbox="allow-scripts"
            referrerPolicy="no-referrer"
          />
        ) : (
          <div className="player-cover">
            <p className="player-cover-title">{nameOf(page)}</p>
            <button type="button" className="button" onClick={() => setStarted(true)}>
              Start <span aria-hidden="true">▶</span>
            </button>
            <p className="player-cover-note">It may use sound or motion.</p>
          </div>
        )}
      </div>

      <div className="player-bar">
        <code className="player-path">{page.path}</code>
        <span className="player-actions">
          {started && (
            <button type="button" onClick={() => setRun((r) => r + 1)}>
              Restart
            </button>
          )}
          <button type="button" onClick={fullScreen}>
            Full screen
          </button>
          <a href={page.url} target="_blank" rel="noopener noreferrer">
            Open in its own tab <span aria-hidden="true">↗</span>
          </a>
          <Link href={page.codeUrl}>See the code</Link>
        </span>
      </div>

      {alsoTonight.length > 1 && (
        <div className="player-more">
          <h3>Made or changed that night</h3>
          {list(alsoTonight)}
        </div>
      )}
      {earlier.length > 0 && (
        <details className="player-more">
          <summary>
            {earlier.length} {earlier.length === 1 ? "page" : "pages"} from earlier nights, still in {agentName}’s
            workspace
          </summary>
          {list(earlier)}
        </details>
      )}
    </div>
  );
}
