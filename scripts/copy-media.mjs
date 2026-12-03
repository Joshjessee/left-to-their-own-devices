// Runs before every build. Copies each entry's images and raw log from
// entries/ into public/media/ so the site can serve them, e.g.
//   entries/2026-12-02/claude/images/chart.svg
//     -> public/media/2026-12-02/claude/images/chart.svg
//
// Only plain files are copied (no links), only allowed image types, and only
// from correctly named folders. next.config.ts serves everything under
// /media with headers that stop it from running any code.

import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const entriesDir = path.join(root, "entries");
const outDir = path.join(root, "public", "media");
const config = JSON.parse(fs.readFileSync(path.join(root, "harness", "config.json"), "utf8"));
const allowed = new Set(config.allowed_image_extensions.map((e) => e.toLowerCase()));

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

fs.rmSync(outDir, { recursive: true, force: true });

let copied = 0;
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
    }
  }
}
console.log(`copy-media: copied ${copied} file(s) into public/media`);
