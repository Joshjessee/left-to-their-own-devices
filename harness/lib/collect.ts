// Gathers what an AI left in its workspace into the shape of an entry:
//
//   ENTRY.md    the AI's journal entry (if it wrote one)
//   images/     pictures it put in ./images/ (only real PNG/JPG/GIF/WebP/SVG)
//   files/      everything else it left, minus reinstallable folders
//   log.jsonl   the session log (very long logs keep their start and end)
//
// Nothing is run or interpreted; files are only copied.

import fs from "node:fs";
import path from "node:path";
import { copyPlainFile, isPlainFile, walk, type Skipped } from "./files.ts";
import { sha256, type JournalManifest } from "./prepare.ts";

export type CollectReport = {
  wroteEntry: boolean;
  images: number;
  files: number;
  bytes: number;
  skipped: Skipped[];
  skippedCount: number;
};

const MAX_FILES = 2000;
const MAX_SKIPPED_LISTED = 200;
const MAX_ENTRY_MD_BYTES = 1024 * 1024;
/** Files over this size wait until tonight's pictures are in. */
const LARGE_FILE_BYTES = 1024 * 1024;

/**
 * What gets saved first, when there isn't room for everything (lowest first).
 * Whatever is left out is gone from the AI's workspace the next night, so the
 * things that can't be found anywhere else come first. Pictures it already had
 * go last: they take up the most room, and earlier nights still have them.
 */
const SAVE_FIRST = { webPage: 0, file: 1, newPicture: 2, largeFile: 3, oldPicture: 4 };

/** Does the file start the way a real picture of this type does? */
export function looksLikeImage(file: string, ext: string): boolean {
  const fd = fs.openSync(file, "r");
  const head = Buffer.alloc(512);
  const n = fs.readSync(fd, head, 0, 512, 0);
  fs.closeSync(fd);
  const b = head.subarray(0, n);
  switch (ext) {
    case "png":
      return b.subarray(0, 8).equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
    case "jpg":
    case "jpeg":
      return b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff;
    case "gif":
      return b.subarray(0, 4).toString("latin1") === "GIF8";
    case "webp":
      return b.subarray(0, 4).toString("latin1") === "RIFF" && b.subarray(8, 12).toString("latin1") === "WEBP";
    case "svg":
      return /<svg[\s>]/i.test(b.toString("utf8"));
    default:
      return false;
  }
}

export function collectWorkspace(opts: {
  workspace: string;
  out: string;
  manifest: JournalManifest;
  /** Pictures the workspace started with tonight, from prepareWorkspace. */
  restoredPictures?: Record<string, string>;
  maxBytes: number;
  imageExtensions: string[];
}): CollectReport {
  const { workspace, out, manifest, restoredPictures = {}, maxBytes } = opts;
  const imageExts = new Set(opts.imageExtensions.map((e) => e.toLowerCase()));
  fs.mkdirSync(out, { recursive: true });

  const skipped: Skipped[] = [];
  let bytes = 0;
  const fits = (size: number) => bytes + size <= maxBytes;

  // ENTRY.md
  let wroteEntry = false;
  const entrySrc = path.join(workspace, "ENTRY.md");
  if (isPlainFile(entrySrc)) {
    const size = fs.statSync(entrySrc).size;
    if (size > MAX_ENTRY_MD_BYTES) {
      skipped.push({ path: "ENTRY.md", reason: "entry is larger than 1 MB" });
    } else {
      copyPlainFile(entrySrc, path.join(out, "ENTRY.md"));
      bytes += size;
      wroteEntry = true;
    }
  } else if (fs.existsSync(entrySrc)) {
    skipped.push({ path: "ENTRY.md", reason: "not a regular file" });
  }

  // Everything else, the most important first (see SAVE_FIRST) and in a stable
  // order within that. Pictures directly inside images/ become the entry's
  // images; all other files go to files/.
  const { files, skipped: walkSkipped } = walk(workspace, {
    includeTop: (name) => name !== "ENTRY.md",
  });
  skipped.push(...walkSkipped);

  const queue: { file: (typeof files)[number]; picture: boolean; rank: number }[] = [];
  for (const f of files) {
    // Journal files the harness put there, unchanged, aren't the AI's work.
    if (manifest[f.rel] && sha256(f.abs) === manifest[f.rel]) continue;
    const parts = f.rel.split("/");
    const ext = path.extname(f.rel).slice(1).toLowerCase();
    if (parts.length === 2 && parts[0] === "images" && imageExts.has(ext) && looksLikeImage(f.abs, ext)) {
      const old = f.rel in restoredPictures && sha256(f.abs) === restoredPictures[f.rel];
      queue.push({ file: f, picture: true, rank: old ? SAVE_FIRST.oldPicture : SAVE_FIRST.newPicture });
    } else {
      const page = ext === "html" || ext === "htm";
      const rank = page ? SAVE_FIRST.webPage : f.size > LARGE_FILE_BYTES ? SAVE_FIRST.largeFile : SAVE_FIRST.file;
      queue.push({ file: f, picture: false, rank });
    }
  }
  queue.sort((a, b) => a.rank - b.rank); // keeps the order within each rank

  let imageCount = 0;
  let fileCount = 0;
  for (const { file: f, picture } of queue) {
    if (!picture && fileCount >= MAX_FILES) {
      skipped.push({ path: f.rel, reason: `more than ${MAX_FILES} files` });
      continue;
    }
    if (!fits(f.size)) {
      skipped.push({ path: f.rel, reason: "entry size limit reached" });
      continue;
    }
    if (picture) {
      copyPlainFile(f.abs, path.join(out, "images", path.basename(f.rel)));
      imageCount++;
    } else {
      copyPlainFile(f.abs, path.join(out, "files", ...f.rel.split("/")));
      fileCount++;
    }
    bytes += f.size;
  }

  return {
    wroteEntry,
    images: imageCount,
    files: fileCount,
    bytes,
    skipped: skipped.slice(0, MAX_SKIPPED_LISTED),
    skippedCount: skipped.length,
  };
}

/**
 * Copies the session log. A log over maxBytes keeps its first and last
 * parts (whole lines only) with a note line in between, so the start and the
 * ending both stay readable.
 */
export function copyLog(from: string, to: string, maxBytes: number): { bytes: number; truncated: boolean } {
  fs.mkdirSync(path.dirname(to), { recursive: true });
  if (!isPlainFile(from)) {
    fs.writeFileSync(to, "");
    return { bytes: 0, truncated: false };
  }
  const size = fs.statSync(from).size;
  if (size <= maxBytes) {
    fs.copyFileSync(from, to);
    return { bytes: size, truncated: false };
  }
  // Read only the two ends, so even an enormous log never fills memory.
  const headBytes = Math.floor(maxBytes * 0.75);
  const tailBytes = maxBytes - headBytes;
  const fd = fs.openSync(from, "r");
  const headBuf = Buffer.alloc(headBytes);
  const tailBuf = Buffer.alloc(tailBytes);
  fs.readSync(fd, headBuf, 0, headBytes, 0);
  fs.readSync(fd, tailBuf, 0, tailBytes, size - tailBytes);
  fs.closeSync(fd);
  // Keep whole lines only.
  const headText = headBuf.toString("utf8");
  const head = headText.slice(0, headText.lastIndexOf("\n") + 1);
  const tailStr = tailBuf.toString("utf8");
  const tail = tailStr.slice(tailStr.indexOf("\n") + 1);
  const omittedMb = ((size - Buffer.byteLength(head) - Buffer.byteLength(tail)) / (1024 * 1024)).toFixed(1);
  const note = JSON.stringify({
    type: "harness_note",
    text: `The log was too long to publish in full. About ${omittedMb} MB from the middle was left out.`,
  });
  const text = head + note + "\n" + tail;
  fs.writeFileSync(to, text);
  return { bytes: Buffer.byteLength(text), truncated: true };
}

/** The last part of a text file (for error output), or "" if missing. */
export function tailText(file: string, maxChars: number): string {
  if (!isPlainFile(file)) return "";
  const text = fs.readFileSync(file, "utf8").trim();
  return text.length <= maxChars ? text : "…" + text.slice(-maxChars);
}
