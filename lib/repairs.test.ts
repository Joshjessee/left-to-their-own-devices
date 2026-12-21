import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { applyRepairs, findRepairs, REPAIRS, repairedPath, repairsFor, type Repair } from "./repairs.ts";

const sample: Repair = {
  id: "sample",
  agent: "gemini",
  find: "if (typeof x !== 'undefined') {",
  replace: "if ($& safe) {",
  followedBy: [/^\s*start\(\);$/m, /^\s*const x\b/m],
  effect: "nothing happens",
  explanation: "Sample.",
};

const page = (body: string) => `<script>\nfunction start() {\n  ${body}\n}\nstart();\nconst x = 1;\n</script>`;

test("findRepairs: applies when the line appears once and is followed by what makes the bug certain", () => {
  const found = findRepairs("gemini", page(sample.find), [sample]);
  assert.equal(found.length, 1);
  assert.equal(found[0].id, "sample");
  assert.equal(found[0].line, 3);
});

test("findRepairs: only for its own agent", () => {
  assert.deepEqual(findRepairs("claude", page(sample.find), [sample]), []);
});

test("findRepairs: not when the line is missing or appears twice", () => {
  assert.deepEqual(findRepairs("gemini", page("nothing here"), [sample]), []);
  assert.deepEqual(findRepairs("gemini", page(`${sample.find}\n${sample.find}`), [sample]), []);
});

test("findRepairs: not when the rest of the bug isn't there, or comes in the wrong order", () => {
  const noCall = `<script>\n${sample.find}\nconst x = 1;\n</script>`;
  assert.deepEqual(findRepairs("gemini", noCall, [sample]), []);
  const declaredFirst = `<script>\nconst x = 1;\n${sample.find}\nstart();\n</script>`;
  assert.deepEqual(findRepairs("gemini", declaredFirst, [sample]), []);
  const wrongOrder = `<script>\n${sample.find}\nconst x = 1;\nstart();\n</script>`;
  assert.deepEqual(findRepairs("gemini", wrongOrder, [sample]), []);
});

test("applyRepairs: swaps in the replacement text exactly as written", () => {
  const html = page(sample.find);
  const fixed = applyRepairs(html, findRepairs("gemini", html, [sample]));
  assert.ok(fixed.includes("if ($& safe) {"));
  assert.ok(!fixed.includes(sample.find));
  assert.equal(fixed.replace("if ($& safe) {", sample.find), html);
});

test("applyRepairs: no repairs, no change", () => {
  assert.equal(applyRepairs("<p>hi</p>", []), "<p>hi</p>");
});

test("repairedPath: next to the original, with the same extension", () => {
  assert.equal(repairedPath("index.html"), "index.repaired-by-site.html");
  assert.equal(repairedPath("a/b/page.htm"), "a/b/page.repaired-by-site.htm");
  assert.equal(repairedPath("a.b/page"), "a.b/page.repaired-by-site");
  assert.equal(repairedPath(".html"), ".html.repaired-by-site");
});

test("repairsFor: none if the AI already has a file where the copy would go", () => {
  const real = REPAIRS.find((r) => r.id === "gemini-microbial-meadow")!;
  const html = `<script>\nfunction resize() {\n  ${real.find}\n  }\n}\nresize();\nconst microbialMeadow = 1;\n</script>`;
  assert.equal(repairsFor("gemini", "index.html", html, () => false).length, 1);
  assert.deepEqual(repairsFor("gemini", "index.html", html, (rel) => rel === "index.repaired-by-site.html"), []);
  assert.deepEqual(repairsFor("gemini", "index.repaired-by-site.html", html, () => false), []);
});

// The real bug: Gemini's pages from 2026-12-07 on stop with an error as they
// open. Checks the repair still matches them, and leaves the earlier pages
// (which run fine) alone.
const geminiPage = (date: string) => path.join(process.cwd(), "entries", date, "gemini", "files", "index.html");

test("REPAIRS: fixes Gemini's 2026-12-07 page, and only the one line", { skip: !fs.existsSync(geminiPage("2026-12-07")) }, () => {
  const html = fs.readFileSync(geminiPage("2026-12-07"), "utf8");
  const found = findRepairs("gemini", html);
  assert.equal(found.length, 1);
  assert.equal(found[0].id, "gemini-microbial-meadow");
  assert.equal(found[0].line, 425);
  const fixed = applyRepairs(html, found);
  assert.ok(!fixed.includes("typeof microbialMeadow"));
  assert.equal(fixed.split("\n").length, html.split("\n").length);
  const changed = fixed.split("\n").filter((line, i) => line !== html.split("\n")[i]);
  assert.equal(changed.length, 1);
});

test("REPAIRS: leaves Gemini's 2026-12-06 page alone (it runs as written)", { skip: !fs.existsSync(geminiPage("2026-12-06")) }, () => {
  assert.deepEqual(findRepairs("gemini", fs.readFileSync(geminiPage("2026-12-06"), "utf8")), []);
});

test("REPAIRS: every repair has an id, an agent, a find, an effect and an explanation", () => {
  const ids = new Set<string>();
  for (const r of REPAIRS) {
    assert.ok(r.id && !ids.has(r.id));
    ids.add(r.id);
    assert.ok(r.agent && r.find && r.replace !== r.find && r.explanation.length > 40);
    assert.ok(r.effect && !r.effect.endsWith("."), "effect finishes a sentence the site writes");
  }
});
