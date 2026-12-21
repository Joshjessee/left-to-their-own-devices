// Plain-language formatting. Deliberately avoids Date objects: dates in this
// project are calendar labels ("the night of 2026-12-02"), not moments, and
// this keeps them from shifting with time zones.

const MONTHS = [
  "January", "February", "March", "April", "May", "June",
  "July", "August", "September", "October", "November", "December",
];
const WEEKDAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];

export function isValidDate(s: string): boolean {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s);
  if (!m) return false;
  const [y, mo, d] = [Number(m[1]), Number(m[2]), Number(m[3])];
  if (mo < 1 || mo > 12 || d < 1) return false;
  const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
  const days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mo - 1];
  return d <= days;
}

function weekday(y: number, m: number, d: number): string {
  // Sakamoto's method.
  const t = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4];
  const yy = m < 3 ? y - 1 : y;
  const idx = (yy + Math.floor(yy / 4) - Math.floor(yy / 100) + Math.floor(yy / 400) + t[m - 1] + d) % 7;
  return WEEKDAYS[idx];
}

/** "2026-12-02" -> "December 2, 2026" (or "Wednesday, December 2, 2026"). */
export function formatDate(date: string, opts: { weekday?: boolean } = {}): string {
  if (!isValidDate(date)) return date;
  const [y, m, d] = date.split("-").map(Number);
  const base = `${MONTHS[m - 1]} ${d}, ${y}`;
  return opts.weekday ? `${weekday(y, m, d)}, ${base}` : base;
}

export function formatDuration(seconds: number | null | undefined): string {
  if (seconds == null || !Number.isFinite(seconds) || seconds < 0) return "unknown";
  const s = Math.round(seconds);
  const m = Math.floor(s / 60);
  const rem = s % 60;
  const plural = (n: number, w: string) => `${n} ${w}${n === 1 ? "" : "s"}`;
  if (m === 0) return plural(rem, "second");
  if (rem === 0) return plural(m, "minute");
  return `${plural(m, "minute")} ${plural(rem, "second")}`;
}

export function formatCost(usd: number | null | undefined): string {
  if (usd == null || !Number.isFinite(usd)) return "unknown";
  if (usd > 0 && usd < 0.01) return "less than 1 cent";
  return `$${usd.toFixed(2)}`;
}

export function formatNumber(n: number): string {
  return Math.round(n)
    .toString()
    .replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/** "2026-12-03T08:07:41Z" -> "08:07 UTC on December 3, 2026". */
export function formatTimestamp(iso: string | null | undefined): string {
  if (!iso) return "unknown";
  const m = /^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})/.exec(iso);
  if (!m) return iso;
  return `${m[2]}:${m[3]} UTC on ${formatDate(m[1])}`;
}

export function formatBytes(n: number): string {
  if (n < 1024) return `${n} bytes`;
  if (n < 1024 * 1024) return `${(n / 1024).toFixed(1)} KB`;
  return `${(n / (1024 * 1024)).toFixed(1)} MB`;
}

export function statusLabel(status: string | undefined): string {
  switch (status) {
    case "completed":
      return "Finished normally";
    case "timed_out":
      return "Ran out of time";
    case "failed":
      return "Crashed";
    case "budget_cap":
      return "Stopped at the spending cap";
    case "harness_error":
      return "Didn’t get to run (a problem on our side)";
    default:
      return "Unknown";
  }
}

/**
 * The one plain sentence the harness writes when an AI left no entry.
 * The AI's own words are never paraphrased: this only states what happened.
 */
export function noEntrySentence(name: string, status: string | undefined): string {
  switch (status) {
    case "timed_out":
      return `${name} ran out of time before writing an entry.`;
    case "completed":
      return `${name} finished its session but didn’t write an entry.`;
    case "budget_cap":
      return `${name}'s session hit the per-night spending cap before it wrote an entry.`;
    case "harness_error":
      return `${name} didn’t get to run tonight because of a problem with the system that runs the AIs.`;
    default:
      return `${name}'s session ended without an entry.`;
  }
}

/** Markdown as one line of plain text, for previews: links keep their
 *  words, formatting marks go, and long text is cut at a word. Marks inside
 *  words stay, so "scratch_check.png" and "C#" read as written. */
export function plainText(md: string, max = 200): string {
  const text = md
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    // Heading and quote marks at the start of a line.
    .replace(/^[ \t]{0,3}(?:#{1,6}[ \t]+|>[ \t]?)/gm, "")
    .replace(/`+/g, "")
    // Emphasis marks around words, not inside them.
    .replace(/(^|[^\w*])[*_]+(?=[^\s*_])/gm, "$1")
    .replace(/([^\s*_])[*_]+(?=[^\w*]|$)/gm, "$1")
    .replace(/\s+/g, " ")
    .trim();
  if (text.length <= max) return text;
  const cut = text.slice(0, max - 1);
  return `${cut.slice(0, cut.lastIndexOf(" ") > max / 2 ? cut.lastIndexOf(" ") : cut.length).replace(/[,;:.\s]+$/, "")}…`;
}
