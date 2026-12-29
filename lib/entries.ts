// Reads the entries/ folder at build time. Each night is a folder named by
// date, holding one folder per AI:
//
//   entries/2026-12-02/claude/ENTRY.md   written by the AI (may be missing)
//                              meta.json  written by the harness (required)
//                              images/    optional pictures
//                              files/     what the AI left in its workspace
//                              log.jsonl  the raw session log
//
// Every function here runs only while the site is being built. Nothing the
// AIs wrote is ever executed here: it is only read as text. (Web pages an AI
// built can be tried out on the site, but only in visitors' browsers, inside
// a sealed frame. See components/BuildPlayer.tsx.)

import fs from "node:fs";
import path from "node:path";
import { type Build, type BuildPage, isWebPage, NO_BUILD, splitByNight, titleFromHtml } from "./builds.ts";
import { loadAgents, loadHarnessConfig } from "./config.ts";
import { isValidDate } from "./format.ts";
import { parseLog, type LogLine } from "./log.ts";
import { orderForDate } from "./order.ts";
import { parseEntry, type ParsedEntry } from "./parse-entry.ts";
import { isSafeRelativePath, isValidAgentId } from "./paths.ts";
import { repairsFor } from "./repairs.ts";

const ENTRIES = path.join(process.cwd(), "entries");

const MAX_FILES_LISTED = 2000;
const MAX_FILE_DISPLAY_BYTES = 512 * 1024;
const SKIP_DIRS = new Set([".git", "node_modules", "__pycache__", ".venv", "venv", ".cache"]);

export type Meta = {
  sample?: boolean;
  agent: string;
  display_name?: string;
  model_id?: string | null;
  cli?: string;
  cli_version?: string | null;
  prompt_version?: number;
  time_limit_minutes?: number;
  started_at?: string;
  ended_at?: string;
  duration_seconds?: number;
  status: string;
  exit_code?: number | null;
  usage?: Record<string, number>;
  cost_usd?: number | null;
  /** "cli": the AI's own tool reported it. "estimated": added up by the harness. */
  cost_source?: "cli" | "estimated" | null;
  /** Models that used tokens but have no list price in agents/<id>.json, so no cost could be worked out. */
  unpriced_models?: string[];
  secrets_redacted?: number;
  /** Other models the tool called behind the scenes (for example, for helpers). */
  models_used?: string[];
  test_run?: boolean;
  skipped_count?: number;
  skipped?: { path: string; reason: string }[];
  /** Files the harness had lost and put back before this night, and the night each came from. */
  given_back?: { path: string; from: string }[];
  /** Files that weren't saved that night, rebuilt later from its session log. */
  rebuilt_files?: string[];
  log_truncated?: boolean;
  stderr_tail?: string;
  harness_note?: string;
  run_url?: string;
};

export type FileInfo = { path: string; size: number };

export type Entry = {
  date: string;
  agent: string;
  displayName: string;
  sample: boolean;
  meta: Meta;
  parsed: ParsedEntry | null;
  images: string[];
  files: FileInfo[];
  hasLog: boolean;
  logBytes: number;
  /** What it made or changed this night, for the night's build page. */
  build: Build;
};

/** A real file or folder (not a link pointing somewhere else). */
function lstatSafe(p: string): fs.Stats | null {
  try {
    return fs.lstatSync(p);
  } catch {
    return null;
  }
}

function readJsonSafe<T>(p: string): T | null {
  try {
    return JSON.parse(fs.readFileSync(p, "utf8")) as T;
  } catch {
    return null;
  }
}

function listFiles(dir: string): FileInfo[] {
  const out: FileInfo[] = [];
  const walk = (abs: string, rel: string, depth: number) => {
    if (depth > 12 || out.length >= MAX_FILES_LISTED) return;
    let names: string[];
    try {
      names = fs.readdirSync(abs).sort();
    } catch {
      return;
    }
    for (const name of names) {
      const childAbs = path.join(abs, name);
      const childRel = rel ? `${rel}/${name}` : name;
      const st = lstatSafe(childAbs);
      if (!st) continue;
      if (st.isDirectory()) {
        if (!SKIP_DIRS.has(name)) walk(childAbs, childRel, depth + 1);
      } else if (st.isFile()) {
        out.push({ path: childRel, size: st.size });
        if (out.length >= MAX_FILES_LISTED) return;
      }
    }
  };
  walk(dir, "", 0);
  return out;
}

/** True if the two paths are plain files with exactly the same contents. */
function sameFile(a: string, b: string): boolean {
  const sa = lstatSafe(a);
  const sb = lstatSafe(b);
  if (!sa?.isFile() || !sb?.isFile() || sa.size !== sb.size) return false;
  return fs.readFileSync(a).equals(fs.readFileSync(b));
}

/** The <title> of one of the AI's pages, read from the start of the file. */
/** A page's title, and any repairs the site makes to its copy (lib/repairs.ts). */
function readPage(filesDir: string, rel: string, agent: string): BuildPage {
  const file = path.join(filesDir, ...rel.split("/"));
  try {
    if (!fs.lstatSync(file).isFile()) return { path: rel, title: null, repairs: [] };
    const html = fs.readFileSync(file, "utf8");
    const taken = (other: string) => fs.existsSync(path.join(filesDir, ...other.split("/")));
    return { path: rel, title: titleFromHtml(html), repairs: repairsFor(agent, rel, html, taken) };
  } catch {
    return { path: rel, title: null, repairs: [] };
  }
}

/**
 * The folder of the AI's previous night that its workspace was most likely
 * restored from: the same rule as harness/lib/prepare.ts (the most recent
 * earlier night in which it got to work; samples never count).
 */
function previousEntryDir(date: string, agent: string, nights: readonly string[]): string | null {
  for (const night of nights) {
    if (night >= date) continue;
    const dir = path.join(ENTRIES, night, agent);
    const meta = readJsonSafe<Meta>(path.join(dir, "meta.json"));
    if (!meta || typeof meta.status !== "string" || meta.sample === true) continue;
    if (meta.status !== "harness_error") return dir;
  }
  return null;
}

/** Splits the entry's web pages and pictures into this night's and older ones. */
function findBuild(
  dir: string,
  agent: string,
  prevDir: string | null,
  files: FileInfo[],
  images: string[],
  entryText: string,
  givenBack: NonNullable<Meta["given_back"]>,
): Build {
  const isNew = (sub: string, rel: string) =>
    !prevDir || !sameFile(path.join(dir, sub, ...rel.split("/")), path.join(prevDir, sub, ...rel.split("/")));

  // A page the harness put back isn't this night's work unless the AI changed it.
  const untouched = (rel: string) =>
    givenBack.some(
      (g) =>
        g.path === rel &&
        isValidDate(g.from) &&
        sameFile(path.join(dir, "files", ...rel.split("/")), path.join(ENTRIES, g.from, agent, "files", ...rel.split("/"))),
    );

  const pagePaths = files.map((f) => f.path).filter(isWebPage);
  const newPages = pagePaths.filter((p) => isNew("files", p) && !untouched(p));
  const pageSplit = splitByNight(pagePaths, new Set(newPages), entryText);
  const imageSplit = splitByNight(images, new Set(images.filter((img) => isNew("images", img))), entryText);

  const page = (p: string) => readPage(path.join(dir, "files"), p, agent);
  return {
    pages: pageSplit.tonight.map(page),
    otherPages: pageSplit.older.map(page),
    newImages: imageSplit.tonight,
    olderImages: imageSplit.older,
  };
}

function loadEntryFromDisk(
  date: string,
  agent: string,
  allowedImages: string[],
  names: Map<string, string>,
  nights: readonly string[],
): Entry | null {
  if (!isValidDate(date) || !isValidAgentId(agent)) return null;
  const dir = path.join(ENTRIES, date, agent);
  if (!lstatSafe(dir)?.isDirectory()) return null;

  const meta = readJsonSafe<Meta>(path.join(dir, "meta.json"));
  if (!meta || typeof meta.status !== "string") return null;

  const entryPath = path.join(dir, "ENTRY.md");
  const entryText = lstatSafe(entryPath)?.isFile() ? fs.readFileSync(entryPath, "utf8") : null;
  const parsed = entryText !== null ? parseEntry(entryText) : null;

  const imagesDir = path.join(dir, "images");
  const images = lstatSafe(imagesDir)?.isDirectory()
    ? fs
        .readdirSync(imagesDir)
        .filter((f) => allowedImages.includes(path.extname(f).slice(1).toLowerCase()))
        .filter((f) => lstatSafe(path.join(imagesDir, f))?.isFile())
        .sort()
    : [];

  const filesDir = path.join(dir, "files");
  const files = lstatSafe(filesDir)?.isDirectory() ? listFiles(filesDir) : [];

  const logStat = lstatSafe(path.join(dir, "log.jsonl"));

  // A sample (made-up design test) has nothing real to show.
  const build =
    meta.sample === true
      ? NO_BUILD
      : findBuild(
          dir,
          agent,
          previousEntryDir(date, agent, nights),
          files,
          images,
          entryText ?? "",
          meta.given_back ?? [],
        );

  return {
    date,
    agent,
    displayName: meta.display_name ?? names.get(agent) ?? agent,
    sample: meta.sample === true,
    meta,
    parsed,
    images,
    files,
    hasLog: !!logStat?.isFile(),
    logBytes: logStat?.isFile() ? logStat.size : 0,
    build,
  };
}

async function context() {
  const [config, agents, nights] = await Promise.all([loadHarnessConfig(), loadAgents(), listNights()]);
  return {
    allowed: config.allowed_image_extensions.map((e) => e.toLowerCase()),
    names: new Map(agents.map((a) => [a.id, a.display_name])),
    nights,
  };
}

/** All nights that have entries, newest first. */
export async function listNights(): Promise<string[]> {
  "use cache";
  if (!lstatSafe(ENTRIES)?.isDirectory()) return [];
  return fs
    .readdirSync(ENTRIES)
    .filter((d) => isValidDate(d) && lstatSafe(path.join(ENTRIES, d))?.isDirectory())
    .sort()
    .reverse();
}

/** One night's entries, in that night's shuffled order. */
export async function getNight(date: string): Promise<Entry[]> {
  "use cache";
  if (!isValidDate(date)) return [];
  const dir = path.join(ENTRIES, date);
  if (!lstatSafe(dir)?.isDirectory()) return [];
  const { allowed, names, nights } = await context();
  const entries = fs
    .readdirSync(dir)
    .map((agent) => loadEntryFromDisk(date, agent, allowed, names, nights))
    .filter((e): e is Entry => e !== null);
  return orderForDate(date, entries, (e) => e.agent);
}

export async function getEntry(date: string, agent: string): Promise<Entry | null> {
  "use cache";
  const { allowed, names, nights } = await context();
  return loadEntryFromDisk(date, agent, allowed, names, nights);
}

/** One AI's entries, oldest first, like a journal. */
export async function getAgentEntries(agent: string): Promise<Entry[]> {
  "use cache";
  if (!isValidAgentId(agent)) return [];
  const { allowed, names, nights } = await context();
  return nights
    .slice()
    .reverse()
    .map((date) => loadEntryFromDisk(date, agent, allowed, names, nights))
    .filter((e): e is Entry => e !== null);
}

export async function hasSampleEntries(): Promise<boolean> {
  "use cache";
  for (const date of await listNights()) {
    if ((await getNight(date)).some((e) => e.sample)) return true;
  }
  return false;
}

export async function getLog(date: string, agent: string): Promise<{ lines: LogLine[]; total: number } | null> {
  "use cache";
  if (!isValidDate(date) || !isValidAgentId(agent)) return null;
  const p = path.join(ENTRIES, date, agent, "log.jsonl");
  if (!lstatSafe(p)?.isFile()) return null;
  return parseLog(fs.readFileSync(p, "utf8"));
}

export type FileContent = { info: FileInfo; text: string | null; reason?: "binary" | "too-large" };

/**
 * One file from an entry's files/ folder. Only files that appear in the
 * entry's own file list can be opened, so a crafted web address can't reach
 * anything else on disk.
 */
export async function getFile(date: string, agent: string, segments: string[]): Promise<FileContent | null> {
  "use cache";
  if (!isSafeRelativePath(segments)) return null;
  const entry = await getEntry(date, agent);
  if (!entry) return null;
  const rel = segments.join("/");
  const info = entry.files.find((f) => f.path === rel);
  if (!info) return null;
  if (info.size > MAX_FILE_DISPLAY_BYTES) return { info, text: null, reason: "too-large" };
  const buf = fs.readFileSync(path.join(ENTRIES, date, agent, "files", ...segments));
  if (buf.subarray(0, 8192).includes(0)) return { info, text: null, reason: "binary" };
  return { info, text: buf.toString("utf8") };
}
