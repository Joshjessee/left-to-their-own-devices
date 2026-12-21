"use client";

// Runs a web page an AI built, on that night's build page.
//
// Nothing runs until the visitor presses Start. Then the page runs in a
// sealed frame: sandbox="allow-scripts" (and never "allow-same-origin")
// treats it as a nameless site of its own, so it can't reach into this site,
// and the headers on /play (next.config.ts) stop it loading anything from,
// or sending anything to, the rest of the internet. The same headers apply
// if it's opened in its own tab.
//
// If the AI's page stops with an error as it opens, and the site has a fix
// for it (lib/repairs.ts), the site's fixed copy runs instead. A notice above
// the page says so, shows the change, and offers the AI's original.

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import type { AppliedRepair } from "@/lib/repairs";

export type PlayerPage = {
  path: string;
  title: string | null;
  /** Where the copy that runs is served (under /play). */
  url: string;
  /** The page's code in the site's file viewer. */
  codeUrl: string;
  /** Made or changed that night (otherwise left over from an earlier night). */
  tonight: boolean;
  /** The site's fixes to its copy of the page. Usually none. */
  repairs: AppliedRepair[];
  /** Where the site's fixed copy is served, if it has one. */
  repairedUrl: string | null;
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
  // Run the AI's original page rather than the site's fixed copy.
  const [original, setOriginal] = useState(false);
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
  const fixed = page.repairedUrl !== null && page.repairs.length > 0 && !original;
  const frameUrl = fixed && page.repairedUrl ? page.repairedUrl : page.url;

  const open = (i: number) => {
    setCurrent(i);
    setOriginal(false);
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
      {page.repairedUrl !== null && page.repairs.length > 0 && (
        <RepairNotice
          agentName={agentName}
          repairs={page.repairs}
          original={original}
          onSwitch={() => {
            setOriginal((o) => !o);
            setStarted(true);
            setRun((r) => r + 1);
          }}
        />
      )}

      <div className="player-stage" ref={stage}>
        {started ? (
          <iframe
            key={`${frameUrl}|${run}`}
            src={frameUrl}
            title={`${agentName}’s page: ${nameOf(page)}${fixed ? " (the site’s fixed copy)" : ""}`}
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
        <span className="player-path">
          <code>{page.path}</code>
          {fixed && <span className="player-path-note"> · the site’s fixed copy</span>}
        </span>
        <span className="player-actions">
          {started && (
            <button type="button" onClick={() => setRun((r) => r + 1)}>
              Restart
            </button>
          )}
          <button type="button" onClick={fullScreen}>
            Full screen
          </button>
          <a href={frameUrl} target="_blank" rel="noopener noreferrer">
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

const effects = (repairs: AppliedRepair[]) => [...new Set(repairs.map((r) => r.effect))].join("; ");

const lines = (repairs: AppliedRepair[]) => {
  const nums = repairs.map((r) => r.line.toLocaleString("en-US"));
  return nums.length === 1 ? `line ${nums[0]}` : `lines ${nums.slice(0, -1).join(", ")} and ${nums[nums.length - 1]}`;
};

function RepairNotice({
  agentName,
  repairs,
  original,
  onSwitch,
}: {
  agentName: string;
  repairs: AppliedRepair[];
  original: boolean;
  onSwitch: () => void;
}) {
  const what = repairs.length === 1 ? "one line" : `${repairs.length} lines`;
  return (
    <div className="player-repair" role="note">
      {original ? (
        <p>
          <strong>You’re running {agentName}’s original page.</strong> It stops with an error on {lines(repairs)} as
          soon as it opens, so {effects(repairs)}.
        </p>
      ) : (
        <p>
          <strong>
            The site fixed {what} of {agentName}’s code so this page runs.
          </strong>{" "}
          {agentName}’s own page stops with an error on {lines(repairs)} as soon as it opens, so {effects(repairs)}.{" "}
          {agentName}’s files are unchanged: this is a copy.
        </p>
      )}
      <p>
        <button type="button" className="text-button" onClick={onSwitch}>
          {original ? "Run the site’s fixed copy again" : `Run ${agentName}’s original instead`}
        </button>
      </p>
      <details>
        <summary>What was wrong, and the change</summary>
        {repairs.map((r) => (
          <div key={r.id} className="player-repair-change">
            <p>{r.explanation}</p>
            <p className="player-repair-label">
              Line {r.line.toLocaleString("en-US")}, as {agentName} wrote it:
            </p>
            <pre>
              <code>{r.find}</code>
            </pre>
            <p className="player-repair-label">In the site’s copy:</p>
            <pre>
              <code>{r.replace}</code>
            </pre>
          </div>
        ))}
      </details>
    </div>
  );
}
