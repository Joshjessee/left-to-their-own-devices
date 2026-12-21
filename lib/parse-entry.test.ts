import { test } from "node:test";
import assert from "node:assert/strict";
import { firstParagraph, parseEntry, referencedImages, splitPreview } from "./parse-entry.ts";

const structured = `# My title

## What I did

Built a thing.

## Why I did it

Because.

## Technical notes

Some details.
`;

test("structured entry: title, main without technical notes, notes separate", () => {
  const p = parseEntry(structured);
  assert.equal(p.title, "My title");
  assert.equal(p.structured, true);
  assert.match(p.main, /## What I did/);
  assert.match(p.main, /## Why I did it/);
  assert.doesNotMatch(p.main, /Technical notes|Some details/);
  assert.equal(p.technicalNotes, "Some details.");
});

test("headings inside code blocks are ignored", () => {
  const md = `# T

## What I did

\`\`\`python
## Technical notes
# not a title either
\`\`\`

## Why I did it

Reasons.
`;
  const p = parseEntry(md);
  assert.equal(p.structured, true);
  assert.equal(p.technicalNotes, null);
  assert.match(p.main, /## Technical notes/); // still there, inside the code block
});

test("extra sections after technical notes stay on the main page", () => {
  const md = `# T
## What I did
a
## Why I did it
b
## Technical notes
c
## A postscript
d`;
  const p = parseEntry(md);
  assert.equal(p.technicalNotes, "c");
  assert.match(p.main, /## A postscript\nd/);
});

test("unstructured entry is shown whole, as written", () => {
  const md = "I didn't follow the layout.\n\n### Why, roughly\n\nJust because.\n\n## Technical notes\n\nx";
  const p = parseEntry(md);
  assert.equal(p.title, null);
  assert.equal(p.structured, false);
  assert.equal(p.technicalNotes, null);
  assert.equal(p.main, md);
});

test("heading names are matched loosely (case, colon, bold)", () => {
  const p = parseEntry("# T\n## what i did:\na\n## **Why I Did It**\nb\n## Technical Notes.\nc");
  assert.equal(p.structured, true);
  assert.equal(p.technicalNotes, "c");
});

test("'C#' in a title keeps its hash; '#tag' is not a heading", () => {
  assert.equal(parseEntry("# Learning C#\n\ntext").title, "Learning C#");
  assert.equal(parseEntry("#tag line\n\ntext").title, null);
});

test("Windows line endings work", () => {
  const p = parseEntry(structured.replace(/\n/g, "\r\n"));
  assert.equal(p.structured, true);
  assert.equal(p.technicalNotes, "Some details.");
});

test("empty entry", () => {
  const p = parseEntry("");
  assert.equal(p.title, null);
  assert.equal(p.main, "");
});

test("splitPreview leaves short entries whole", () => {
  const r = splitPreview("One paragraph.\n\nTwo paragraphs.");
  assert.equal(r.rest, null);
});

test("splitPreview splits long entries between paragraphs, never inside code", () => {
  const para = "word ".repeat(80).trim();
  const code = "```\nline one\n\nline two after blank\n```";
  const md = [para, code, para, para, para, para].join("\n\n");
  const r = splitPreview(md, 500, 100);
  assert.ok(r.rest);
  // the code block is never cut in half
  const inPreview = r.preview.includes("line one");
  assert.equal(r.preview.includes("line two after blank"), inPreview);
  assert.equal(r.preview + "\n\n" + r.rest, md);
});

test("splitPreview does not end the preview on a bare heading", () => {
  const para = "word ".repeat(60).trim();
  const md = [para, para, "## Why I did it", para, para, para].join("\n\n");
  const r = splitPreview(md, 2 * para.length + 10, 50);
  assert.ok(r.rest);
  assert.ok(!r.preview.trimEnd().endsWith("## Why I did it"));
  assert.ok(r.rest!.startsWith("## Why I did it"));
});

test("splitPreview keeps a sentence ending in ':' with what it introduces", () => {
  const para = "word ".repeat(60).trim();
  const md = [para, "Here's what came out:", "![chart](images/c.svg)", para, para, para].join("\n\n");
  const r = splitPreview(md, para.length + 5, 50);
  assert.ok(r.preview.endsWith("![chart](images/c.svg)"));
});

test("referencedImages finds embedded pictures in several spellings", () => {
  const md = '![a](images/one.png) ![b](./images/two%20words.svg) ![c](<images/three words.gif> "title") ![d](images/four.png?v=2)';
  assert.deepEqual([...referencedImages(md)].sort(), ["four.png", "one.png", "three words.gif", "two words.svg"]);
});

test("referencedImages ignores pictures only named in a sentence or linked", () => {
  // A real entry said "The result is in images/weave.svg" without embedding
  // it, and the picture vanished from the page. It must stay in the gallery.
  const md = "The result is in images/weave.svg and [see this](images/link.png), or `images/code.png`.";
  assert.deepEqual([...referencedImages(md)], []);
});

test("firstParagraph: the first real paragraph, after any headings", () => {
  assert.equal(firstParagraph("## What I did\n\nI drew a map.\nIt took a while.\n\nThen more."), "I drew a map.\nIt took a while.");
  assert.equal(firstParagraph("## What I did\nRight under the heading.\n\n## Why"), "Right under the heading.");
});

test("firstParagraph: skips pictures, code, tables and rules; keeps list words without bullets", () => {
  const md = "![a map](images/map.png)\n\n```\ncode here\n```\n\n| a | b |\n|---|---|\n\n---\n\n- first thing\n- second thing";
  assert.equal(firstParagraph(md), "first thing\nsecond thing");
});

test("firstParagraph: null when there's nothing to preview", () => {
  assert.equal(firstParagraph(""), null);
  assert.equal(firstParagraph("## Only a heading\n\n![pic](images/a.png)"), null);
});
