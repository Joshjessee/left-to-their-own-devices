// Runs before every build. Copies each entry's images and raw log from
// entries/ into public/media/ so the site can serve them, e.g.
//   entries/2026-12-02/claude/images/chart.svg
//     -> public/media/2026-12-02/claude/images/chart.svg
//
// If an AI left a web page (an .html file) in its workspace, its files are
// also copied into public/play/, laid out as they were in its workspace, so
// the night's build page can run them:
//   entries/2026-12-02/codex/files/glass.html
//     -> public/play/2026-12-02/codex/glass.html
//
// If the site repairs one of those pages (see lib/repairs.ts), the fixed copy
// is written next to the original, e.g. public/play/.../index.repaired-by-site.html.
// The AI's own files in entries/ are never changed.
//
// Only plain files are copied (no links), only allowed types, and only from
// correctly named folders. next.config.ts serves everything under /media
// with headers that stop it from running any code, and everything under
// /play with headers that seal it off (see the notes there).

import fs from "node:fs";
import path from "node:path";
import { applyRepairs, repairedPath, repairsFor } from "../lib/repairs.ts";

const root = process.cwd();
const entriesDir = path.join(root, "entries");
const outDir = path.join(root, "public", "media");
const config = JSON.parse(fs.readFileSync(path.join(root, "harness", "config.json"), "utf8"));
const allowed = new Set(config.allowed_image_extensions.map((e) => e.toLowerCase()));

const playDir = path.join(root, "public", "play");
// What a web page might load: pages, styles, scripts, data, pictures, sounds.
const playable = new Set([
  "html", "htm", "css", "js", "mjs", "json", "txt", "csv",
  "svg", "png", "jpg", "jpeg", "gif", "webp", "avif", "wav", "mp3", "ogg",
]);
// The same folders the site leaves out of an entry's file list (lib/entries.ts).
const skipDirs = new Set([".git", "node_modules", "__pycache__", ".venv", "venv", ".cache"]);

const isDate = (s) => /^\d{4}-\d{2}-\d{2}$/.test(s);
const isAgent = (s) => /^[a-z0-9][a-z0-9-]{0,39}$/.test(s);
const isPlainFile = (p) => {
  try {
    return fs.lstatSync(p).isFile();
  } catch {
    return false;
  }
};
const isPlainDir = (p) => {
  try {
    return fs.lstatSync(p).isDirectory();
  } catch {
    return false;
  }
};

/** Plain files under a folder, with their paths inside it ("a/b.html"). */
function walkFiles(dir) {
  const out = [];
  const walk = (abs, rel, depth) => {
    if (depth > 12) return;
    for (const name of fs.readdirSync(abs).sort()) {
      const childAbs = path.join(abs, name);
      const childRel = rel ? `${rel}/${name}` : name;
      if (isPlainDir(childAbs)) {
        if (!skipDirs.has(name)) walk(childAbs, childRel, depth + 1);
      } else if (isPlainFile(childAbs)) {
        out.push({ abs: childAbs, rel: childRel });
      }
    }
  };
  walk(dir, "", 0);
  return out;
}

const extOf = (name) => path.extname(name).slice(1).toLowerCase();

/** Copies an entry's workspace files into public/play if it holds a web page. */
function copyPlayable(src, dest, agent) {
  const filesDir = path.join(src, "files");
  if (!isPlainDir(filesDir)) return 0;
  const files = walkFiles(filesDir);
  const pages = files.filter((f) => ["html", "htm"].includes(extOf(f.rel)));
  if (pages.length === 0) return 0;

  let n = 0;
  const copy = (from, rel) => {
    const to = path.join(dest, ...rel.split("/"));
    if (fs.existsSync(to)) return;
    try {
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(from, to);
      n++;
    } catch {
      // A name that clashes with a folder, say: leave it out.
    }
  };
  for (const f of files) if (playable.has(extOf(f.rel))) copy(f.abs, f.rel);

  // Pictures live in images/ in the AI's workspace. Copy them too, but only
  // when one of its pages refers to that folder (they're large, and already
  // served from /media for the entry itself).
  const imagesDir = path.join(src, "images");
  if (isPlainDir(imagesDir) && pages.some((p) => fs.readFileSync(p.abs, "utf8").includes("images/"))) {
    for (const name of fs.readdirSync(imagesDir)) {
      const from = path.join(imagesDir, name);
      if (allowed.has(extOf(name)) && isPlainFile(from)) copy(from, `images/${name}`);
    }
  }

  // The site's fixed copies of pages that stop with an error as they open.
  const taken = (rel) => fs.existsSync(path.join(filesDir, ...rel.split("/")));
  for (const p of pages) {
    const html = fs.readFileSync(p.abs, "utf8");
    const repairs = repairsFor(agent, p.rel, html, taken);
    if (repairs.length === 0) continue;
    const to = path.join(dest, ...repairedPath(p.rel).split("/"));
    if (fs.existsSync(to) || !fs.existsSync(path.dirname(to))) continue;
    fs.writeFileSync(to, applyRepairs(html, repairs));
    n++;
    repaired++;
  }
  return n;
}

fs.rmSync(outDir, { recursive: true, force: true });
fs.rmSync(playDir, { recursive: true, force: true });

let copied = 0;
let played = 0;
let repaired = 0;
if (isPlainDir(entriesDir)) {
  for (const date of fs.readdirSync(entriesDir).filter(isDate)) {
    const nightDir = path.join(entriesDir, date);
    if (!isPlainDir(nightDir)) continue;
    for (const agent of fs.readdirSync(nightDir).filter(isAgent)) {
      const src = path.join(nightDir, agent);
      if (!isPlainDir(src)) continue;
      const dest = path.join(outDir, date, agent);

      const imagesDir = path.join(src, "images");
      if (isPlainDir(imagesDir)) {
        for (const name of fs.readdirSync(imagesDir)) {
          const from = path.join(imagesDir, name);
          if (!allowed.has(path.extname(name).slice(1).toLowerCase()) || !isPlainFile(from)) continue;
          fs.mkdirSync(path.join(dest, "images"), { recursive: true });
          fs.copyFileSync(from, path.join(dest, "images", name));
          copied++;
        }
      }

      const log = path.join(src, "log.jsonl");
      if (isPlainFile(log)) {
        fs.mkdirSync(dest, { recursive: true });
        fs.copyFileSync(log, path.join(dest, "log.jsonl"));
        copied++;
      }

      played += copyPlayable(src, path.join(playDir, date, agent), agent);
    }
  }
}
console.log(
  `copy-media: copied ${copied} file(s) into public/media and ${played} into public/play` +
    (repaired ? ` (${repaired} of them the site's fixed copies of broken pages)` : ""),
);
