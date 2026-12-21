// Splits an AI's ENTRY.md into the parts the website shows.
//
// The rule from the brief: if the AI used the layout we asked for, pull out
// the title and move "## Technical notes" to the details page. If it didn't,
// don't force it: show the whole entry, as written, on the main page.
// Nothing here rewrites or summarizes the AI's words.

export type ParsedEntry = {
  /** Text of a leading "# " heading, if the entry starts with one. */
  title: string | null;
  /** True when the entry has both "## What I did" and "## Why I did it". */
  structured: boolean;
  /** Markdown for the main page: everything except the title line, and
   *  (for structured entries) the Technical notes section. */
  main: string;
  /** Markdown under "## Technical notes" (structured entries only). */
  technicalNotes: string | null;
};

type Line = { text: string; inFence: boolean };

const FENCE_OPEN = /^ {0,3}(`{3,}|~{3,})/;
// ATX heading. A closing run of #'s only counts if preceded by whitespace,
// so "Learning C#" keeps its "#".
const ATX = /^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$/;

/** Split into lines, marking which ones are inside fenced code blocks. */
export function scanLines(md: string): Line[] {
  const out: Line[] = [];
  let fence: string | null = null;
  for (const text of md.replace(/\r\n?/g, "\n").split("\n")) {
    if (fence === null) {
      const m = FENCE_OPEN.exec(text);
      if (m) {
        fence = m[1];
        out.push({ text, inFence: true });
      } else {
        out.push({ text, inFence: false });
      }
    } else {
      const t = text.trim();
      if (t.length >= fence.length && t[0] === fence[0] && /^(`+|~+)$/.test(t)) {
        fence = null;
      }
      out.push({ text, inFence: true });
    }
  }
  return out;
}

function heading(line: Line | undefined): { level: number; text: string } | null {
  if (!line || line.inFence) return null;
  const m = ATX.exec(line.text);
  if (!m) return null;
  return { level: m[1].length, text: (m[2] ?? "").trim() };
}

function stripEmphasis(s: string): string {
  return s.replace(/^[*_]+|[*_]+$/g, "").trim();
}

function normalize(name: string): string {
  return stripEmphasis(name)
    .toLowerCase()
    .replace(/\s+/g, " ")
    .replace(/[\s:.]+$/, "")
    .trim();
}

const join = (lines: Line[]) => lines.map((l) => l.text).join("\n");

export function parseEntry(md: string): ParsedEntry {
  const lines = scanLines(md);

  let start = 0;
  while (start < lines.length && lines[start].text.trim() === "") start++;

  let title: string | null = null;
  const first = heading(lines[start]);
  if (first && first.level === 1 && first.text) {
    title = stripEmphasis(first.text);
    start++;
  }

  const body = lines.slice(start);
  const sections = body
    .map((line, i) => ({ i, h: heading(line) }))
    .filter((x): x is { i: number; h: { level: number; text: string } } => !!x.h && x.h.level <= 2);

  const h2Names = new Set(sections.filter((s) => s.h.level === 2).map((s) => normalize(s.h.text)));
  const structured = h2Names.has("what i did") && h2Names.has("why i did it");

  let technicalNotes: string | null = null;
  let mainLines = body;
  if (structured) {
    const idx = sections.findIndex((s) => s.h.level === 2 && normalize(s.h.text) === "technical notes");
    if (idx !== -1) {
      const from = sections[idx].i;
      const to = idx + 1 < sections.length ? sections[idx + 1].i : body.length;
      technicalNotes = join(body.slice(from + 1, to)).trim() || null;
      mainLines = [...body.slice(0, from), ...body.slice(to)];
    }
  }

  return { title, structured, main: join(mainLines).trim(), technicalNotes };
}

/**
 * For long entries on the home page: the first few paragraphs, and the rest
 * (shown behind "Keep reading"). Splits only between blocks, never inside a
 * code block, and never ends the preview on a bare heading. Returns
 * rest = null when the entry is short enough to show whole.
 */
export function splitPreview(
  md: string,
  maxChars = 1200,
  minRest = 300,
): { preview: string; rest: string | null } {
  const blocks: string[][] = [];
  let cur: string[] = [];
  for (const line of scanLines(md)) {
    if (!line.inFence && line.text.trim() === "") {
      if (cur.length) {
        blocks.push(cur);
        cur = [];
      }
    } else {
      cur.push(line.text);
    }
  }
  if (cur.length) blocks.push(cur);

  const texts = blocks.map((b) => b.join("\n"));
  let used = 0;
  let n = 0;
  while (n < texts.length && used < maxChars) {
    used += texts[n].length;
    n++;
  }
  // "Here's what came out:" introduces the next block, so keep them together.
  for (let extra = 0; extra < 2 && n < texts.length && /:\s*$/.test(texts[n - 1]); extra++) n++;
  while (n > 1 && blocks[n - 1].length === 1 && heading({ text: blocks[n - 1][0], inFence: false })) {
    n--;
  }

  const rest = texts.slice(n).join("\n\n");
  if (n >= texts.length || rest.length < minRest) return { preview: md.trim(), rest: null };
  return { preview: texts.slice(0, n).join("\n\n"), rest };
}

/**
 * The first paragraph of an entry, for a one-line preview of it. Skips
 * headings, pictures on their own, code, tables and rules; a list counts,
 * without its bullets. Null if there's no such paragraph.
 */
export function firstParagraph(md: string): string | null {
  const blocks: string[][] = [];
  let cur: string[] = [];
  const end = () => {
    if (cur.length) blocks.push(cur);
    cur = [];
  };
  for (const line of scanLines(md)) {
    if (line.inFence || line.text.trim() === "") end();
    else if (heading(line)) end();
    else cur.push(line.text);
  }
  end();

  const skip = (text: string) =>
    /^\s*!\[[^\]]*\]\([^)]*\)\s*$/.test(text) || // a picture on its own
    /^\s*\|/.test(text) || // a table
    /^\s*([-*_])(\s*\1){2,}\s*$/.test(text) || // a rule
    /^\s*</.test(text); // raw HTML
  for (const block of blocks) {
    if (block.every(skip)) continue;
    return block
      .filter((text) => !skip(text))
      .map((text) => text.replace(/^\s*(?:[-*+]|\d+[.)])\s+/, ""))
      .join("\n");
  }
  return null;
}

/**
 * Names of files under images/ that the markdown embeds as pictures
 * (`![alt](images/x.png)`), so they're already shown inline. A path merely
 * named in a sentence or used as a plain link doesn't count: those pictures
 * still go in the gallery. When unsure, this errs toward showing a picture
 * twice rather than hiding it.
 */
export function referencedImages(md: string): Set<string> {
  const found = new Set<string>();
  const re = /!\[[^\]]*\]\(\s*(?:<(?:\.\/)?images\/([^>]+)>|(?:\.\/)?images\/([^\s)]+))/g;
  for (const m of md.matchAll(re)) {
    const raw = (m[1] ?? m[2]).split(/[?#]/)[0];
    try {
      found.add(decodeURIComponent(raw));
    } catch {
      found.add(raw);
    }
  }
  return found;
}
