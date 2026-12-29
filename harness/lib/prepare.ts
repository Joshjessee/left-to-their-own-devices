// Builds a fresh workspace for one AI, before it runs.
//
// The workspace starts empty except for that AI's own past work:
//   ./journal/<date>.md   its own earlier ENTRY.md files (never anyone else's)
//   everything else       restored from its most recent merged entry in which
//                         it actually worked (files/ goes back to the top,
//                         images/ to ./images/). A night that never got to work
//                         holds none of its files, so it's passed over.
//   files we lost         put back once from an earlier night, if the harness
//                         dropped them by mistake (harness/give-back.json).
// Sample entries (made-up design tests) are never used.

import crypto from "node:crypto";
import fs from "node:fs";
import path from "node:path";
import { copyPlainFile, isPlainDir, isPlainFile, isValidDate, neverGotToWork, readJson, walk } from "./files.ts";

/** The night a run belongs to. A run that starts before `cutoffHour` o'clock
 *  local time counts as the previous evening's night; from then on, as
 *  tonight's. That is the local date `cutoffHour` hours before `now`.
 *
 *  The default, noon, is for runs started by hand. Scheduled runs pass a later
 *  cutoff (`scheduled_run_cutoff_hour` in harness/config.json), because GitHub
 *  sometimes starts the 1:07 a.m. run many hours late. */
export function nightFor(now: Date, timeZone: string, cutoffHour = 12): string {
  if (!Number.isInteger(cutoffHour) || cutoffHour < 1 || cutoffHour > 23) {
    throw new Error(`The cutoff hour must be a whole number from 1 to 23, not ${cutoffHour}`);
  }
  const earlier = new Date(now.getTime() - cutoffHour * 60 * 60 * 1000);
  return new Intl.DateTimeFormat("en-CA", { timeZone, year: "numeric", month: "2-digit", day: "2-digit" }).format(
    earlier,
  );
}

/** A night's date in words, e.g. "2026-12-16" -> "Wednesday, December 16, 2026". */
export function nightInWords(night: string): string {
  if (!isValidDate(night)) throw new Error(`Not a valid date: ${night}`);
  // Read as noon UTC and shown in UTC, so no time zone can shift the day.
  return new Intl.DateTimeFormat("en-US", {
    timeZone: "UTC",
    weekday: "long",
    year: "numeric",
    month: "long",
    day: "numeric",
  }).format(new Date(`${night}T12:00:00Z`));
}

/** The nightly prompt with the time limit and tonight's date filled in. The
 *  AI isn't otherwise told the date: without it, it can only guess the day by
 *  counting its journal, which goes wrong when a night is still waiting for
 *  review. */
export function fillPrompt(template: string, timeLimitMinutes: number, night: string): string {
  return (
    template
      .replaceAll("{TIME_LIMIT}", String(timeLimitMinutes))
      .replaceAll("{TONIGHT}", nightInWords(night))
      .trim() + "\n"
  );
}

/** Dates (oldest first) that have a real, merged entry for this agent before `night`. */
export function pastNights(entriesDir: string, agent: string, night: string): string[] {
  if (!isPlainDir(entriesDir)) return [];
  return fs
    .readdirSync(entriesDir)
    .filter((d) => isValidDate(d) && d < night)
    .filter((d) => {
      const metaFile = path.join(entriesDir, d, agent, "meta.json");
      if (!isPlainFile(metaFile)) return false;
      try {
        return readJson<{ sample?: boolean }>(metaFile).sample !== true;
      } catch {
        return false;
      }
    })
    .sort();
}

export type JournalManifest = Record<string, string>; // "journal/<date>.md" -> sha256

/** Files the harness lost by mistake, to put back once (harness/give-back.json). */
export type GiveBack = {
  agent: string;
  /** The night whose entry holds them. */
  from: string;
  /** Where they are in that entry's files/ folder. */
  paths: string[];
};
export type GivenBack = { path: string; from: string };

export type PrepareReport = {
  journalEntries: number;
  restoredFrom: string | null;
  restoredFiles: number;
  manifest: JournalManifest;
  /** The pictures it starts with: "images/<name>" -> sha256. */
  restoredPictures: Record<string, string>;
  /** Lost files put back tonight. Recorded in meta.json, which is how later nights know it's done. */
  givenBack: GivenBack[];
};

/** Was this file already put back on one of these nights? */
function alreadyGivenBack(entriesDir: string, agent: string, nights: string[], item: GivenBack): boolean {
  return nights.some((d) => {
    const meta = readJson<{ given_back?: GivenBack[] }>(path.join(entriesDir, d, agent, "meta.json"));
    return (meta.given_back ?? []).some((g) => g.path === item.path && g.from === item.from);
  });
}

export function sha256(file: string): string {
  return crypto.createHash("sha256").update(fs.readFileSync(file)).digest("hex");
}

export function prepareWorkspace(opts: {
  entriesDir: string;
  agent: string;
  night: string;
  workspace: string;
  giveBack?: GiveBack[];
}): PrepareReport {
  const { entriesDir, agent, night, workspace } = opts;
  if (fs.existsSync(workspace) && fs.readdirSync(workspace).length > 0) {
    throw new Error("Workspace must be a new, empty folder.");
  }
  fs.mkdirSync(workspace, { recursive: true });

  const nights = pastNights(entriesDir, agent, night);
  const latest = nights.findLast((d) => !neverGotToWork(path.join(entriesDir, d, agent))) ?? null;

  // 1. Restore what it left last time.
  let restoredFiles = 0;
  const restoredPictures: Record<string, string> = {};
  if (latest) {
    const entry = path.join(entriesDir, latest, agent);
    for (const f of walk(path.join(entry, "files"), { skipGenerated: false }).files) {
      copyPlainFile(f.abs, path.join(workspace, ...f.rel.split("/")));
      restoredFiles++;
    }
    const imagesDir = path.join(entry, "images");
    for (const f of walk(imagesDir, { skipGenerated: false }).files) {
      const to = path.join(workspace, "images", ...f.rel.split("/"));
      if (!fs.existsSync(to)) {
        copyPlainFile(f.abs, to);
        restoredFiles++;
        restoredPictures[`images/${f.rel}`] = sha256(to);
      }
    }
  }

  // 2. Put back files the harness lost, once: after a merged night has had
  //    them, they're the AI's to keep, change or delete. Never replaces a file.
  const givenBack: GivenBack[] = [];
  const worked = nights.filter((d) => !neverGotToWork(path.join(entriesDir, d, agent)));
  for (const { from, paths } of (opts.giveBack ?? []).filter((g) => g.agent === agent && g.from < night)) {
    for (const rel of paths) {
      const lost = path.join(entriesDir, from, agent, "files", ...rel.split("/"));
      const to = path.join(workspace, ...rel.split("/"));
      if (!isPlainFile(lost) || fs.existsSync(to) || alreadyGivenBack(entriesDir, agent, worked, { path: rel, from })) continue;
      copyPlainFile(lost, to);
      givenBack.push({ path: rel, from });
    }
  }

  // 3. Its own journal. Written last, so these are always the real entries.
  const manifest: JournalManifest = {};
  const journalDir = path.join(workspace, "journal");
  if (fs.existsSync(journalDir) && !isPlainDir(journalDir)) fs.rmSync(journalDir, { force: true });
  for (const d of nights) {
    const src = path.join(entriesDir, d, agent, "ENTRY.md");
    if (!isPlainFile(src)) continue;
    const to = path.join(journalDir, `${d}.md`);
    fs.rmSync(to, { recursive: true, force: true });
    copyPlainFile(src, to);
    manifest[`journal/${d}.md`] = sha256(to);
  }

  return {
    journalEntries: Object.keys(manifest).length,
    restoredFrom: latest,
    restoredFiles,
    manifest,
    restoredPictures,
    givenBack,
  };
}
