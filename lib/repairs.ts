// Site repairs: small fixes the site makes to a COPY of an AI's web page,
// when the AI's own page has a bug that stops it from running at all.
//
// The AI's files in entries/ are never changed. scripts/copy-media.mjs writes
// the fixed copy next to the original in public/play/ (so the page's own
// files still load), and the night's build page runs the copy by default. It
// says plainly, above the Start button, that the site changed it, shows the
// exact line before and after, and has a button to run the AI's original.
//
// A repair only applies where its exact line appears exactly once, followed
// by the things that make the bug certain. If the AI ever changes that code,
// the repair stops applying by itself and its page runs as written.
//
// This file is also loaded by scripts/copy-media.mjs, straight from the .ts
// file, so keep it to plain code (no imports, no TypeScript-only features
// such as enums).

export type Repair = {
  id: string;
  /** The AI whose pages this applies to. */
  agent: string;
  /** The exact text to change. It must appear exactly once in the page. */
  find: string;
  /** What the site's copy has instead. */
  replace: string;
  /**
   * Patterns that must all appear after `find`, in this order, for the
   * repair to apply. They're what make the bug certain, so a page where the
   * same line is harmless is left alone.
   */
  followedBy: RegExp[];
  /** What a visitor sees on the AI's original page, finishing "so ...". */
  effect: string;
  /** What was wrong and what the change does, in plain words. */
  explanation: string;
};

/** A repair that applies to one page. Plain data, so it can be cached. */
export type AppliedRepair = {
  id: string;
  find: string;
  replace: string;
  effect: string;
  explanation: string;
  /** The line of the AI's original file that the site changes. */
  line: number;
};

export const REPAIRS: readonly Repair[] = [
  {
    id: "gemini-microbial-meadow",
    agent: "gemini",
    find: "if (typeof microbialMeadow !== 'undefined' && microbialMeadow) {",
    replace: "if ((() => { try { return microbialMeadow; } catch { return false; } })()) {",
    followedBy: [
      // The page sizes its scene as soon as it opens...
      /^[ \t]*resize\(\);[ \t]*$/m,
      // ...before the line that creates the meadow.
      /^[ \t]*(?:const|let)[ \t]+microbialMeadow\b/m,
    ],
    effect: "the scene behind the text is never drawn, and none of its buttons work",
    explanation:
      "When the page opens, it sizes its scene to fit the window, and that step also tries to set up the microbial meadow. " +
      "But the meadow is only created much further down the page, so at that moment it doesn’t exist yet. " +
      "Gemini wrote a check for exactly this case. The trouble is that the meadow is made with const, and in JavaScript " +
      "even asking whether a const exists before the line that creates it is an error. So the page stops right there, " +
      "before its animation or any of its controls are set up. The site’s copy uses a check that works. Gemini’s code sets " +
      "the meadow up properly right after creating it, so from then on the page runs as Gemini wrote it.",
  },
];

/** Where `needle` appears in `haystack`, if it appears exactly once. */
function onlyPlace(haystack: string, needle: string): number | null {
  const at = haystack.indexOf(needle);
  if (at < 0 || haystack.indexOf(needle, at + 1) >= 0) return null;
  return at;
}

/** True if the patterns all match after `from`, one after another. */
function followedInOrder(html: string, from: number, patterns: readonly RegExp[]): boolean {
  let pos = from;
  for (const pattern of patterns) {
    const m = new RegExp(pattern.source, pattern.flags.replace("g", "")).exec(html.slice(pos));
    if (!m) return false;
    pos += m.index + m[0].length;
  }
  return true;
}

/** The repairs that apply to one of an AI's pages (usually none). */
export function findRepairs(agent: string, html: string, repairs: readonly Repair[] = REPAIRS): AppliedRepair[] {
  const out: AppliedRepair[] = [];
  for (const r of repairs) {
    if (r.agent !== agent || !r.find) continue;
    const at = onlyPlace(html, r.find);
    if (at === null || !followedInOrder(html, at + r.find.length, r.followedBy)) continue;
    out.push({
      id: r.id,
      find: r.find,
      replace: r.replace,
      effect: r.effect,
      explanation: r.explanation,
      line: html.slice(0, at).split("\n").length,
    });
  }
  return out;
}

/** The page with the repairs made. The replacement text is used as is. */
export function applyRepairs(html: string, repairs: readonly AppliedRepair[]): string {
  let out = html;
  for (const r of repairs) {
    const at = onlyPlace(out, r.find);
    if (at === null) continue;
    out = out.slice(0, at) + r.replace + out.slice(at + r.find.length);
  }
  return out;
}

const MARK = ".repaired-by-site";

/** Where the site's fixed copy goes: "a/index.html" -> "a/index.repaired-by-site.html". */
export function repairedPath(rel: string): string {
  const slash = rel.lastIndexOf("/");
  const dot = rel.lastIndexOf(".");
  return dot > slash + 1 ? `${rel.slice(0, dot)}${MARK}${rel.slice(dot)}` : `${rel}${MARK}`;
}

/**
 * The repairs the site makes to the page at `rel`, or none. None if the AI
 * already has a file where the fixed copy would go (`taken` says), so the
 * site never puts a "fixed" label on a file the AI wrote.
 */
export function repairsFor(agent: string, rel: string, html: string, taken: (rel: string) => boolean): AppliedRepair[] {
  if (rel.includes(MARK) || taken(repairedPath(rel))) return [];
  return findRepairs(agent, html);
}
