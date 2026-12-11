// Reads the weekly rundowns in weeks/ at build time. Each week is one
// markdown file named after the first night it covers:
//
//   weeks/2026-12-03.md   covers the nights of December 3 to 9
//
// The file's layout:
//
//   # Title of the week
//
//   A short summary: everything before the first "## " heading. It's shown
//   on the Weekly page and at the top of the week's own page.
//
//   ## A section
//
//   The full breakdown: everything from the first "## " heading on, shown
//   only on the week's own page.
//
// These are written for the site (see "The weekly rundown" in RUNBOOK.md),
// not by the AIs taking part.

import fs from "node:fs";
import path from "node:path";
import { isValidDate } from "./format.ts";
import { scanLines } from "./parse-entry.ts";

const WEEKS = path.join(process.cwd(), "weeks");
const MAX_BYTES = 256 * 1024;

export type ParsedWeek = {
  title: string | null;
  /** Markdown before the first "## " heading (the title line left out). */
  summary: string;
  /** Markdown from the first "## " heading on. */
  body: string;
};

export type Week = ParsedWeek & {
  /** The first night it covers, also its address: /weeks/<start>. */
  start: string;
  /** The last night it covers: six days after the first. */
  end: string;
  /** 1 for the first week, 2 for the next, and so on. */
  number: number;
};

/** Splits a weekly rundown into its title, short summary and full breakdown.
 *  Headings inside code blocks don't count. */
export function parseWeek(md: string): ParsedWeek {
  const lines = scanLines(md);
  let title: string | null = null;
  let titleLine = -1;
  const firstText = lines.findIndex((l) => l.text.trim() !== "");
  if (firstText >= 0 && !lines[firstText].inFence) {
    const m = /^ {0,3}#[ \t]+(.+?)[ \t]*#*[ \t]*$/.exec(lines[firstText].text);
    if (m) {
      title = m[1].trim();
      titleLine = firstText;
    }
  }
  let split = lines.findIndex((l, i) => i > titleLine && !l.inFence && /^ {0,3}##[ \t]/.test(l.text));
  if (split < 0) split = lines.length;
  const text = (from: number, to: number) =>
    lines
      .slice(from, to)
      .map((l) => l.text)
      .join("\n")
      .trim();
  return { title, summary: text(titleLine + 1, split), body: text(split, lines.length) };
}

/** "2026-12-03" plus 6 days -> "2026-12-09". Calendar arithmetic only. */
export function addDays(date: string, days: number): string {
  const [y, m, d] = date.split("-").map(Number);
  const t = new Date(Date.UTC(y, m - 1, d + days));
  const pad = (n: number) => String(n).padStart(2, "0");
  return `${t.getUTCFullYear()}-${pad(t.getUTCMonth() + 1)}-${pad(t.getUTCDate())}`;
}

/** "December 3–9, 2026", or "December 31, 2026 – January 6, 2027" across a month or year. */
export function formatRange(start: string, end: string): string {
  const MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
  ];
  const [y1, m1, d1] = start.split("-").map(Number);
  const [y2, m2, d2] = end.split("-").map(Number);
  if (y1 === y2 && m1 === m2) return `${MONTHS[m1 - 1]} ${d1}–${d2}, ${y1}`;
  if (y1 === y2) return `${MONTHS[m1 - 1]} ${d1} – ${MONTHS[m2 - 1]} ${d2}, ${y1}`;
  return `${MONTHS[m1 - 1]} ${d1}, ${y1} – ${MONTHS[m2 - 1]} ${d2}, ${y2}`;
}

/** The published nights a week covers, oldest first, each with its number
 *  (1 for the first night ever published). `nights` is newest first, as
 *  listNights gives it. */
export function nightsInWeek(
  week: { start: string; end: string },
  nights: readonly string[],
): { date: string; number: number }[] {
  return nights
    .map((date, i) => ({ date, number: nights.length - i }))
    .filter((n) => n.date >= week.start && n.date <= week.end)
    .reverse();
}

/** "Week 1 · Nights 1–7", or just "Week 1" before any of its nights are out. */
export function weekLabel(week: Week, nights: readonly string[]): string {
  const ns = nightsInWeek(week, nights);
  if (ns.length === 0) return `Week ${week.number}`;
  const first = ns[0].number;
  const last = ns[ns.length - 1].number;
  return `Week ${week.number} · ${first === last ? `Night ${first}` : `Nights ${first}–${last}`}`;
}

/** Markdown as one line of plain text, for link previews: links keep their
 *  words, formatting marks go, and long text is cut at a word. */
export function plainText(md: string, max = 200): string {
  const text = md
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/[*_`#>]/g, "")
    .replace(/\s+/g, " ")
    .trim();
  if (text.length <= max) return text;
  const cut = text.slice(0, max - 1);
  return `${cut.slice(0, cut.lastIndexOf(" ") > max / 2 ? cut.lastIndexOf(" ") : cut.length).replace(/[,;:.\s]+$/, "")}…`;
}

function isPlainFile(p: string): boolean {
  try {
    return fs.lstatSync(p).isFile();
  } catch {
    return false;
  }
}

/** Every weekly rundown, newest first. */
export async function listWeeks(): Promise<Week[]> {
  "use cache";
  let names: string[];
  try {
    names = fs.readdirSync(WEEKS);
  } catch {
    return [];
  }
  const starts = names
    .map((f) => /^(\d{4}-\d{2}-\d{2})\.md$/.exec(f)?.[1])
    .filter((d): d is string => !!d && isValidDate(d))
    .filter((d) => isPlainFile(path.join(WEEKS, `${d}.md`)) && fs.statSync(path.join(WEEKS, `${d}.md`)).size <= MAX_BYTES)
    .sort();
  return starts
    .map((start, i) => ({
      ...parseWeek(fs.readFileSync(path.join(WEEKS, `${start}.md`), "utf8")),
      start,
      end: addDays(start, 6),
      number: i + 1,
    }))
    .reverse();
}

export async function getWeek(start: string): Promise<Week | null> {
  "use cache";
  if (!isValidDate(start)) return null;
  return (await listWeeks()).find((w) => w.start === start) ?? null;
}
