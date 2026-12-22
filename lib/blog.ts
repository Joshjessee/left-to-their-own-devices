// Reads Josh's blog posts in blog/ at build time. Each post is one markdown
// file named after its date and its address:
//
//   blog/2026-12-21-what-would-an-ai-build.md
//     -> /blog/what-would-an-ai-build, dated December 21, 2026
//
// The file starts with the post's title ("# Title"), and the rest is the
// post. Pictures go in public/blog-images/ (see "The blog" in RUNBOOK.md).

import fs from "node:fs";
import path from "node:path";
import { isValidDate, plainText } from "./format.ts";
import { parseWeek } from "./weeks.ts";

const BLOG = path.join(process.cwd(), "blog");

export type Post = {
  /** Its address: /blog/<slug>. */
  slug: string;
  date: string;
  title: string;
  /** The post itself, in markdown, without the title line. */
  body: string;
  /** The first words of the post, for the Blog page and link previews. */
  excerpt: string;
};

/** Turns a file's name and text into a post, or null if it isn't named like one. */
export function parsePost(fileName: string, md: string): Post | null {
  const m = /^(\d{4}-\d{2}-\d{2})-([a-z0-9]+(?:-[a-z0-9]+)*)\.md$/.exec(fileName);
  if (!m || !isValidDate(m[1])) return null;
  // Posts start with a title line, just like the weekly rundowns.
  const { title, summary, body: sections } = parseWeek(md);
  const body = [summary, sections].filter(Boolean).join("\n\n");
  const withoutHeadings = body.replace(/^ {0,3}#{1,6}[ \t].*$/gm, "");
  return { slug: m[2], date: m[1], title: title ?? "Untitled post", body, excerpt: plainText(withoutHeadings) };
}

/** Every blog post, newest first. */
export async function listPosts(): Promise<Post[]> {
  "use cache";
  if (!fs.existsSync(BLOG)) return [];
  return fs
    .readdirSync(BLOG, { withFileTypes: true })
    .filter((f) => f.isFile() && f.name.endsWith(".md"))
    .map((f) => parsePost(f.name, fs.readFileSync(path.join(BLOG, f.name), "utf8")))
    .filter((p) => p !== null)
    .sort((a, b) => b.date.localeCompare(a.date) || a.slug.localeCompare(b.slug));
}

export async function getPost(slug: string): Promise<Post | null> {
  "use cache";
  return (await listPosts()).find((p) => p.slug === slug) ?? null;
}
