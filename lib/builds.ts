// Works out what an AI built on a given night, for that night's "build" page:
// the web pages it made or changed (which visitors can try out) and the
// pictures it made or changed.
//
// Everything an AI leaves in its workspace carries over to the next night,
// so each night's folder also holds its older work. Comparing with the AI's
// previous night shows what's new. (lib/entries.ts does the comparing; the
// functions here only sort out the results, so they're easy to test.)

import type { AppliedRepair } from "./repairs.ts";

export type BuildPage = {
  /** Where the page is in the AI's files/ folder, e.g. "glass.html". */
  path: string;
  /** The page's own <title>, if it has one. */
  title: string | null;
  /**
   * Fixes the site makes to its copy of the page, when the AI's own page
   * stops with an error as it opens (lib/repairs.ts). Usually none.
   */
  repairs: AppliedRepair[];
};

export type Build = {
  /** Web pages made or changed this night. The ones its entry names come first. */
  pages: BuildPage[];
  /** Web pages from earlier nights, still in its workspace. */
  otherPages: BuildPage[];
  /** Pictures made or changed this night. The ones its entry names come first. */
  newImages: string[];
  /** Pictures from earlier nights, still in its workspace. */
  olderImages: string[];
};

export const NO_BUILD: Build = { pages: [], otherPages: [], newImages: [], olderImages: [] };

/** A file a browser can open as a page. */
export function isWebPage(path: string): boolean {
  return /\.html?$/i.test(path);
}

/** True if the entry's text names this file, by its path or just its file name. */
export function mentions(text: string, path: string): boolean {
  const name = path.split("/").pop() ?? path;
  return text.includes(path) || text.includes(name);
}

/**
 * Splits files into this night's (new or changed) and older ones. This
 * night's are sorted with the ones the entry names first, then by path.
 */
export function splitByNight(
  paths: readonly string[],
  changed: ReadonlySet<string>,
  entryText: string,
): { tonight: string[]; older: string[] } {
  const byPath = (a: string, b: string) => a.localeCompare(b);
  const named = (p: string) => (mentions(entryText, p) ? 0 : 1);
  const tonight = paths.filter((p) => changed.has(p)).sort((a, b) => named(a) - named(b) || byPath(a, b));
  const older = paths.filter((p) => !changed.has(p)).sort(byPath);
  return { tonight, older };
}

const ENTITIES: Record<string, string> = { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " " };

/** The text of a page's <title>, or null. Only ever shown as plain text. */
export function titleFromHtml(html: string): string | null {
  const m = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(html);
  if (!m) return null;
  const text = m[1]
    .replace(/<[^>]*>/g, "")
    .replace(/&(#x[0-9a-f]+|#\d+|[a-z]+);/gi, (whole, code: string) => {
      const c = code.toLowerCase();
      if (c.startsWith("#x")) return safeChar(parseInt(c.slice(2), 16)) ?? whole;
      if (c.startsWith("#")) return safeChar(parseInt(c.slice(1), 10)) ?? whole;
      return ENTITIES[c] ?? whole;
    })
    .replace(/\s+/g, " ")
    .trim();
  if (!text) return null;
  return text.length > 120 ? `${text.slice(0, 119)}…` : text;
}

function safeChar(n: number): string | null {
  if (!Number.isInteger(n) || n < 32 || n > 0x10ffff || (n >= 0xd800 && n <= 0xdfff)) return null;
  return String.fromCodePoint(n);
}

/** A picture the site's replay tool can show being drawn, shape by shape. */
export function isDrawing(image: string): boolean {
  return /\.svg$/i.test(image);
}

/** A short tag for a night in a list of nights (an AI's journal), or null. */
export function buildTag(build: Build): string | null {
  if (build.pages.length > 0) return "A page to try";
  if (build.newImages.some(isDrawing)) return "A drawing to watch";
  if (build.newImages.length === 1) return "A picture";
  if (build.newImages.length > 1) return `${build.newImages.length} pictures`;
  return null;
}

/** What the link to a night's build page says, or null when there's nothing to show. */
export function buildLinkLabel(build: Build): string | null {
  if (build.pages.length > 0) return "Interact with the build";
  if (build.newImages.some(isDrawing)) return "Watch it being drawn";
  if (build.newImages.length === 1) return "See the picture up close";
  if (build.newImages.length > 1) return "See the pictures up close";
  return null;
}
