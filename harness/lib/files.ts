// Walking an AI's workspace safely.
//
// Everything in the workspace was made by an AI with full control of its
// machine, so it is treated as untrusted: symbolic links are never followed,
// only plain files are read, and file names must work on every computer
// (including Josh's Windows PC, where names like "a:b" or "CON" break a
// checkout).

import fs from "node:fs";
import path from "node:path";

export type FileItem = { rel: string; abs: string; size: number };
export type Skipped = { path: string; reason: string };

/** Folders that hold reinstallable or generated stuff, not the AI's work. */
const SKIP_DIRS = new Set([
  ".git",
  "node_modules",
  "__pycache__",
  ".venv",
  "venv",
  ".cache",
  ".npm",
  ".pnpm-store",
  ".yarn",
  ".pytest_cache",
  ".mypy_cache",
  ".ruff_cache",
  ".tox",
  ".next",
  ".nuxt",
  ".svelte-kit",
  ".turbo",
  ".parcel-cache",
  ".gradle",
  ".cargo",
  ".rustup",
]);

/** Files that are junk, or that would change how git treats other files. */
const SKIP_FILES = new Set([".DS_Store", "Thumbs.db", ".gitattributes", ".gitmodules"]);
const SKIP_EXTENSIONS = new Set([".pyc", ".pyo"]);

const WINDOWS_RESERVED = /^(con|prn|aux|nul|com[0-9¹²³]|lpt[0-9¹²³])(\..*)?$/i;

/** Max length of a path inside an entry's files/ folder, so the full path
 *  in a checkout stays well under Windows' 260-character limit. */
export const MAX_REL_PATH = 180;
const MAX_DEPTH = 24;

/** Why a single file or folder name can't be kept, or null if it's fine. */
export function nameProblem(name: string): string | null {
  if (name === "" || name === "." || name === "..") return "invalid name";
  if (name.includes("�")) return "name isn't valid text";
  if (Buffer.byteLength(name) > 200) return "name is too long";
  if (/[\u0000-\u001f\u007f<>:"|?*\\/]/.test(name)) return "name has characters that don't work on every computer";
  if (/[. ]$/.test(name)) return "name ends with a dot or space";
  if (WINDOWS_RESERVED.test(name)) return "name is reserved on Windows";
  return null;
}

/** Why a folder should be skipped as reinstallable/generated, or null. */
function skipDirReason(abs: string, name: string): string | null {
  if (SKIP_DIRS.has(name)) return "reinstallable or generated folder";
  // A Python virtual environment under any name.
  if (isPlainFile(path.join(abs, "pyvenv.cfg"))) return "reinstallable or generated folder";
  // A Rust build folder.
  if (name === "target" && isPlainFile(path.join(path.dirname(abs), "Cargo.toml"))) {
    return "reinstallable or generated folder";
  }
  return null;
}

export function lstatSafe(p: string): fs.Stats | null {
  try {
    return fs.lstatSync(p);
  } catch {
    return null;
  }
}

export function isPlainFile(p: string): boolean {
  return lstatSafe(p)?.isFile() ?? false;
}

export function isPlainDir(p: string): boolean {
  return lstatSafe(p)?.isDirectory() ?? false;
}

type WalkOptions = {
  /** Skip reinstallable folders like node_modules (default true). */
  skipGenerated?: boolean;
  /** Called for each top-level name; return false to leave it out silently. */
  includeTop?: (name: string) => boolean;
  /** Stop looking after this many entries (protects against huge trees). */
  maxEntries?: number;
};

/**
 * Lists every plain file under root, in a stable order, with paths that are
 * safe to recreate anywhere. Anything left out is reported in `skipped`.
 */
export function walk(
  root: string,
  opts: WalkOptions = {},
): { files: FileItem[]; skipped: Skipped[]; truncated: boolean } {
  const { skipGenerated = true, includeTop, maxEntries = 50_000 } = opts;
  const files: FileItem[] = [];
  const skipped: Skipped[] = [];
  const seenLower = new Set<string>();
  let seen = 0;
  let stopped = false;

  const visit = (absDir: string, relDir: string, depth: number) => {
    let names: string[];
    try {
      names = fs.readdirSync(absDir).sort();
    } catch {
      skipped.push({ path: relDir || ".", reason: "folder couldn't be read" });
      return;
    }
    for (const name of names) {
      if (stopped) return;
      if (++seen > maxEntries) {
        stopped = true;
        skipped.push({ path: relDir || ".", reason: `too many files (stopped looking after ${maxEntries})` });
        return;
      }
      if (depth === 0 && includeTop && !includeTop(name)) continue;
      const abs = path.join(absDir, name);
      const rel = relDir ? `${relDir}/${name}` : name;
      const problem = nameProblem(name);
      if (problem) {
        skipped.push({ path: rel, reason: problem });
        continue;
      }
      if (rel.length > MAX_REL_PATH) {
        skipped.push({ path: rel, reason: "path is too long" });
        continue;
      }
      const lower = rel.toLowerCase();
      if (seenLower.has(lower)) {
        skipped.push({ path: rel, reason: "another file has the same name in different capitals" });
        continue;
      }
      const st = lstatSafe(abs);
      if (!st) {
        skipped.push({ path: rel, reason: "couldn't be read" });
      } else if (st.isSymbolicLink()) {
        skipped.push({ path: rel, reason: "shortcut (symbolic link)" });
      } else if (st.isDirectory()) {
        const reason = skipGenerated ? skipDirReason(abs, name) : null;
        if (reason) {
          skipped.push({ path: rel + "/", reason });
        } else if (depth + 1 >= MAX_DEPTH) {
          skipped.push({ path: rel + "/", reason: "folders nested too deeply" });
        } else {
          seenLower.add(lower);
          visit(abs, rel, depth + 1);
        }
      } else if (st.isFile()) {
        if (skipGenerated && (SKIP_FILES.has(name) || SKIP_EXTENSIONS.has(path.extname(name).toLowerCase()))) {
          skipped.push({ path: rel, reason: "junk or git control file" });
          continue;
        }
        seenLower.add(lower);
        files.push({ rel, abs, size: st.size });
      } else {
        skipped.push({ path: rel, reason: "not a regular file" });
      }
    }
  };

  if (isPlainDir(root)) visit(root, "", 0);
  return { files, skipped, truncated: stopped };
}

/** Copies one plain file, creating folders as needed. Never follows links. */
export function copyPlainFile(from: string, to: string): void {
  fs.mkdirSync(path.dirname(to), { recursive: true });
  fs.copyFileSync(from, to, fs.constants.COPYFILE_EXCL);
  fs.chmodSync(to, 0o644);
}

export function readJson<T>(file: string): T {
  return JSON.parse(fs.readFileSync(file, "utf8")) as T;
}

export function writeJson(file: string, value: unknown): void {
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(value, null, 2) + "\n");
}

export function isValidDate(s: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(s)) return false;
  const d = new Date(`${s}T00:00:00Z`);
  return !Number.isNaN(d.getTime()) && d.toISOString().slice(0, 10) === s;
}

export function isValidAgentId(s: string): boolean {
  return /^[a-z0-9][a-z0-9-]{0,39}$/.test(s);
}

/**
 * Whether an entry folder records a run that never got to work (status
 * "harness_error"): the run stopped before the model replied, so the folder
 * holds no work by the AI.
 */
export function neverGotToWork(entryDir: string): boolean {
  const metaFile = path.join(entryDir, "meta.json");
  if (!isPlainFile(metaFile) || fs.statSync(metaFile).size > 256 * 1024) return false;
  try {
    return readJson<{ status?: unknown }>(metaFile).status === "harness_error";
  } catch {
    return false;
  }
}
