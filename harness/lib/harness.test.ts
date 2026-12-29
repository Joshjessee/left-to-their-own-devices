import { test } from "node:test";
import assert from "node:assert/strict";
import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { collectWorkspace, copyLog } from "./collect.ts";
import { nameProblem, walk } from "./files.ts";
import {
  buildMeta,
  decideStatus,
  estimateCost,
  priceFor,
  summarizeClaudeLog,
  summarizeLog,
  unpricedModels,
  type AgentConfig,
} from "./meta.ts";
import { fillPrompt, nightFor, nightInWords, pastNights, prepareWorkspace, type GiveBack } from "./prepare.ts";
import { githubBranchReader, nightInBranches, planNight, type BranchReader } from "./plan.ts";
import { isReplaceable, publishNight, pullRequestText } from "./publish.ts";
import { redactDir, redactText } from "./redact.ts";

const isWindows = process.platform === "win32";
const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), "ltod-"));
const put = (root: string, rel: string, content: string | Buffer = "x") => {
  const p = path.join(root, ...rel.split("/"));
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, content);
};
const read = (root: string, rel: string) => fs.readFileSync(path.join(root, ...rel.split("/")), "utf8");
const exists = (root: string, rel: string) => fs.existsSync(path.join(root, ...rel.split("/")));
// Built at run time so no key-shaped string sits in the repository.
const fakeKey = () => "sk-ant-" + "api03-" + crypto.randomBytes(24).toString("hex");
const PNG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 0]);
const SVG = '<svg xmlns="http://www.w3.org/2000/svg"></svg>';

const claude: AgentConfig = {
  id: "claude",
  display_name: "Claude",
  cli: "Claude Code",
  cli_version: "2.1.332",
  model_id: "claude-sonnet-5-5",
  pricing_usd_per_million_tokens: {
    "claude-sonnet-5-5": { input: 2, output: 10, cache_read: 0.1, cache_write_5m: 2.5, cache_write_1h: 4 },
  },
};

// ---------- names and walking ----------

test("names that break on some computers are refused", () => {
  assert.equal(nameProblem("notes.md"), null);
  assert.equal(nameProblem(".gitignore"), null);
  for (const bad of ["a:b", "CON", "nul.txt", "trailing.", "trailing ", "a\\b", "x\u0001", "", ".."]) {
    assert.ok(nameProblem(bad), `expected a problem with ${JSON.stringify(bad)}`);
  }
});

test("walk skips reinstallable folders, virtual environments and git control files", () => {
  const root = tmp();
  put(root, "keep/me.py");
  put(root, "node_modules/pkg/index.js");
  put(root, "myenv/pyvenv.cfg");
  put(root, "myenv/lib/site.py");
  put(root, ".git/config");
  put(root, "sub/.gitattributes", "* filter=evil");
  put(root, "x.pyc");
  const { files, skipped } = walk(root);
  assert.deepEqual(files.map((f) => f.rel), ["keep/me.py"]);
  assert.ok(skipped.some((s) => s.path === "node_modules/"));
  assert.ok(skipped.some((s) => s.path === "myenv/"));
  assert.ok(skipped.some((s) => s.path === "sub/.gitattributes"));
});

test("walk never follows symbolic links", { skip: isWindows }, () => {
  const root = tmp();
  put(root, "real.txt");
  fs.symlinkSync("/etc/passwd", path.join(root, "link"));
  const { files, skipped } = walk(root);
  assert.deepEqual(files.map((f) => f.rel), ["real.txt"]);
  assert.ok(skipped.some((s) => s.path === "link" && /link/.test(s.reason)));
});

// ---------- secret scrubbing ----------

test("redactText replaces the exact key and common key shapes", () => {
  const key = fakeKey();
  const gh = "gh" + "p_" + "A1".repeat(18);
  const r = redactText(`key=${key} token=${gh} done`, [key]);
  assert.equal(r.text, "key=[REDACTED] token=[REDACTED] done");
  assert.equal(r.count, 2);
});

test("redactText leaves ordinary text alone", () => {
  const text = "I used scikit-learn and sk-learn-is-a-nickname, plus a task-list. AIza is short here.";
  // Blank or very short "secrets" are ignored rather than matching everywhere.
  assert.deepEqual(redactText(text, ["", "short"]), { text, count: 0 });
});

test("redactDir edits text files and removes binary files that contain a key", () => {
  const dir = tmp();
  const key = fakeKey();
  put(dir, "notes.txt", `here: ${key}`);
  put(dir, "picture.png", Buffer.concat([PNG, Buffer.from(key)]));
  put(dir, "clean.txt", "nothing to see");
  const { total, findings } = redactDir(dir, [key]);
  assert.equal(total, 2);
  assert.equal(read(dir, "notes.txt"), "here: [REDACTED]");
  assert.ok(!exists(dir, "picture.png"));
  assert.deepEqual(findings.map((f) => f.action).sort(), ["removed", "replaced"]);
});

test("redactDir removes a file whose name contains a key, without repeating the name", () => {
  const dir = tmp();
  const key = fakeKey();
  put(dir, `${key}.txt`, "hi");
  const { findings } = redactDir(dir, [key]);
  assert.equal(fs.readdirSync(dir).length, 0);
  assert.ok(!JSON.stringify(findings).includes(key));
});

// ---------- night date and workspace preparation ----------

test("fillPrompt: fills in the time limit and tonight's date in words", () => {
  assert.equal(nightInWords("2026-12-16"), "Wednesday, December 16, 2026");
  assert.equal(nightInWords("2027-01-01"), "Friday, January 1, 2027");
  assert.equal(
    fillPrompt("  Up to {TIME_LIMIT} minutes. Tonight is {TONIGHT}.  ", 20, "2026-12-13"),
    "Up to 20 minutes. Tonight is Sunday, December 13, 2026.\n",
  );
  assert.throws(() => fillPrompt("{TONIGHT}", 20, "2026-13-01"));
});

test("nightFor: the scheduled 08:07 UTC run counts as the previous Phoenix evening", () => {
  assert.equal(nightFor(new Date("2026-12-03T08:07:00Z"), "America/Phoenix"), "2026-12-02");
  assert.equal(nightFor(new Date("2026-12-03T23:30:00Z"), "America/Phoenix"), "2026-12-03");
});

test("nightFor: a scheduled run GitHub starts late still counts as the previous evening until the cutoff", () => {
  const tz = "America/Phoenix";
  // December 5, 2026: GitHub started the 1:07 a.m. run at 10:07 a.m.
  assert.equal(nightFor(new Date("2026-12-05T17:07:00Z"), tz, 18), "2026-12-04");
  // 1:30 p.m.: past noon, so a run started by hand counts as tonight, a scheduled one as last night.
  assert.equal(nightFor(new Date("2026-12-05T20:30:00Z"), tz), "2026-12-05");
  assert.equal(nightFor(new Date("2026-12-05T20:30:00Z"), tz, 18), "2026-12-04");
  // One minute before 6 p.m., and 6 p.m. itself.
  assert.equal(nightFor(new Date("2026-12-06T00:59:00Z"), tz, 18), "2026-12-04");
  assert.equal(nightFor(new Date("2026-12-06T01:00:00Z"), tz, 18), "2026-12-05");
  // The on-time 1:07 a.m. run is the previous evening either way.
  assert.equal(nightFor(new Date("2026-12-05T08:07:00Z"), tz, 18), "2026-12-04");
});

test("nightFor: with the 11 p.m. cutoff, even a run GitHub starts 15+ hours late counts as last night", () => {
  const tz = "America/Phoenix";
  // December 9, 2026: GitHub started the 1:07 a.m. run at 4:24 p.m.
  assert.equal(nightFor(new Date("2026-12-09T23:24:00Z"), tz, 23), "2026-12-08");
  // The last backup (2:37 a.m.) started 20 hours late: still last night.
  assert.equal(nightFor(new Date("2026-12-10T05:37:00Z"), tz, 23), "2026-12-08");
  // One minute before 11 p.m., and 11 p.m. itself.
  assert.equal(nightFor(new Date("2026-12-10T05:59:00Z"), tz, 23), "2026-12-08");
  assert.equal(nightFor(new Date("2026-12-10T06:00:00Z"), tz, 23), "2026-12-09");
  // The on-time runs: 1:07 and 2:37 a.m.
  assert.equal(nightFor(new Date("2026-12-10T08:07:00Z"), tz, 23), "2026-12-09");
  assert.equal(nightFor(new Date("2026-12-10T09:37:00Z"), tz, 23), "2026-12-09");
});

test("nightFor: refuses a cutoff hour that isn't a whole hour from 1 to 23", () => {
  for (const bad of [0, 24, -1, 12.5, Number.NaN]) {
    assert.throws(() => nightFor(new Date("2026-12-05T17:07:00Z"), "America/Phoenix", bad));
  }
});

function makeEntries() {
  const entries = tmp();
  // A sample (must be ignored), two real Claude nights, another AI, and a future night.
  put(entries, "2026-11-28/claude/meta.json", JSON.stringify({ sample: true, agent: "claude" }));
  put(entries, "2026-11-28/claude/ENTRY.md", "sample entry");
  put(entries, "2026-11-29/claude/meta.json", JSON.stringify({ agent: "claude" }));
  put(entries, "2026-11-29/claude/ENTRY.md", "first real night");
  put(entries, "2026-11-29/claude/files/old.txt", "older file");
  put(entries, "2026-11-30/claude/meta.json", JSON.stringify({ agent: "claude" }));
  put(entries, "2026-11-30/claude/ENTRY.md", "second real night");
  put(entries, "2026-11-30/claude/files/project/main.py", "print(1)");
  put(entries, "2026-11-30/claude/files/journal/my-notes.md", "notes I kept");
  put(entries, "2026-11-30/claude/images/chart.png", PNG);
  put(entries, "2026-11-30/claude/log.jsonl", "{}");
  put(entries, "2026-11-30/gemini/meta.json", JSON.stringify({ agent: "gemini" }));
  put(entries, "2026-11-30/gemini/ENTRY.md", "gemini's entry");
  put(entries, "2026-12-05/claude/meta.json", JSON.stringify({ agent: "claude" }));
  put(entries, "2026-12-05/claude/ENTRY.md", "from the future");
  return entries;
}

test("pastNights uses only real entries for this AI, before tonight", () => {
  assert.deepEqual(pastNights(makeEntries(), "claude", "2026-12-01"), ["2026-11-29", "2026-11-30"]);
});

test("prepareWorkspace restores the latest files and only this AI's own journal", () => {
  const ws = path.join(tmp(), "workspace");
  const report = prepareWorkspace({ entriesDir: makeEntries(), agent: "claude", night: "2026-12-01", workspace: ws });
  assert.equal(report.restoredFrom, "2026-11-30");
  assert.equal(read(ws, "project/main.py"), "print(1)");
  assert.ok(exists(ws, "images/chart.png"));
  assert.ok(!exists(ws, "old.txt"), "only the latest night's files come back");
  assert.equal(read(ws, "journal/2026-11-29.md"), "first real night");
  assert.equal(read(ws, "journal/2026-11-30.md"), "second real night");
  assert.equal(read(ws, "journal/my-notes.md"), "notes I kept");
  assert.ok(!exists(ws, "journal/2026-11-28.md"), "samples never reach the journal");
  assert.ok(!exists(ws, "journal/2026-12-05.md"));
  assert.ok(!exists(ws, "log.jsonl") && !exists(ws, "meta.json") && !exists(ws, "ENTRY.md"));
  assert.ok(!fs.readdirSync(path.join(ws, "journal")).some((f) => read(ws, `journal/${f}`).includes("gemini")));
  assert.deepEqual(Object.keys(report.manifest).sort(), ["journal/2026-11-29.md", "journal/2026-11-30.md"]);
});

test("a night that never got to work doesn't wipe the AI's files", () => {
  const entries = makeEntries();
  put(entries, "2026-12-01/claude/meta.json", JSON.stringify({ agent: "claude", status: "harness_error" }));
  const ws = path.join(tmp(), "workspace");
  const report = prepareWorkspace({ entriesDir: entries, agent: "claude", night: "2026-12-02", workspace: ws });
  assert.equal(report.restoredFrom, "2026-11-30", "files come from the last night it actually worked");
  assert.equal(read(ws, "project/main.py"), "print(1)");
});

test("prepareWorkspace puts back files the harness lost, once", () => {
  const entries = makeEntries();
  const giveBack = [
    { agent: "claude", from: "2026-11-29", paths: ["old.txt", "never-existed.txt"] },
    { agent: "gemini", from: "2026-11-29", paths: ["not-for-claude.txt"] },
  ];
  const run = (night: string) => {
    const ws = path.join(tmp(), "workspace");
    return { ws, ...prepareWorkspace({ entriesDir: entries, agent: "claude", night, workspace: ws, giveBack }) };
  };
  const first = run("2026-12-01");
  assert.deepEqual(first.givenBack, [{ path: "old.txt", from: "2026-11-29" }]);
  assert.equal(read(first.ws, "old.txt"), "older file");

  // Still waiting for review, or it never got to work: put back again.
  put(entries, "2026-12-01/claude/meta.json", JSON.stringify({ status: "harness_error", given_back: first.givenBack }));
  assert.equal(run("2026-12-02").givenBack.length, 1);

  // Once a night that had it is merged, it's the AI's to delete.
  put(entries, "2026-12-01/claude/meta.json", JSON.stringify({ status: "completed", given_back: first.givenBack }));
  const later = run("2026-12-02");
  assert.deepEqual(later.givenBack, []);
  assert.ok(!exists(later.ws, "old.txt"));
});

test("prepareWorkspace never puts a lost file back over one the AI has", () => {
  const ws = path.join(tmp(), "workspace");
  const entries = makeEntries();
  put(entries, "2026-11-30/claude/files/old.txt", "a newer one");
  const giveBack = [{ agent: "claude", from: "2026-11-29", paths: ["old.txt"] }];
  const r = prepareWorkspace({ entriesDir: entries, agent: "claude", night: "2026-12-01", workspace: ws, giveBack });
  assert.deepEqual(r.givenBack, []);
  assert.equal(read(ws, "old.txt"), "a newer one");
});

test("harness/give-back.json only names files that are really there", () => {
  const root = path.resolve(import.meta.dirname, "..", "..");
  const list = JSON.parse(read(root, "harness/give-back.json")) as GiveBack[];
  for (const { agent, from, paths } of list) {
    for (const p of paths) assert.ok(exists(root, `entries/${from}/${agent}/files/${p}`), `${from}/${agent}: ${p}`);
  }
});

test("prepareWorkspace refuses a folder that isn't empty", () => {
  const ws = tmp();
  put(ws, "leftover.txt");
  assert.throws(() => prepareWorkspace({ entriesDir: makeEntries(), agent: "claude", night: "2026-12-01", workspace: ws }));
});

// ---------- collecting ----------

test("collect: entry, real pictures, files; journal copies and junk left out", () => {
  const ws = path.join(tmp(), "workspace");
  const { manifest } = prepareWorkspace({ entriesDir: makeEntries(), agent: "claude", night: "2026-12-01", workspace: ws });
  put(ws, "ENTRY.md", "# Tonight\n\n## What I did\n\nThings.");
  put(ws, "images/new.svg", SVG);
  put(ws, "images/fake.png", "not a picture");
  put(ws, "images/deep/nested.png", PNG);
  put(ws, "journal/my-notes.md", "notes I kept, updated");
  put(ws, "node_modules/x/index.js");
  const out = path.join(tmp(), "out");
  const r = collectWorkspace({ workspace: ws, out, manifest, maxBytes: 1024 * 1024, imageExtensions: ["png", "svg"] });

  assert.ok(r.wroteEntry);
  assert.deepEqual(fs.readdirSync(path.join(out, "images")).sort(), ["chart.png", "new.svg"]);
  assert.ok(exists(out, "files/images/fake.png"), "a fake picture is kept as a plain file");
  assert.ok(exists(out, "files/images/deep/nested.png"));
  assert.ok(exists(out, "files/project/main.py"));
  assert.equal(read(out, "files/journal/my-notes.md"), "notes I kept, updated");
  assert.ok(!exists(out, "files/journal/2026-11-30.md"), "unchanged journal copies aren't the AI's work");
  assert.ok(!exists(out, "files/node_modules"));
  assert.ok(r.skipped.some((s) => s.path === "node_modules/"));
});

test("collect stops adding files at the size limit and says so", () => {
  const ws = tmp();
  put(ws, "a.bin", Buffer.alloc(600));
  put(ws, "b.bin", Buffer.alloc(600));
  const out = path.join(tmp(), "out");
  const r = collectWorkspace({ workspace: ws, out, manifest: {}, maxBytes: 1000, imageExtensions: [] });
  assert.equal(r.files, 1);
  assert.ok(r.skipped.some((s) => s.path === "b.bin" && /size limit/.test(s.reason)));
  assert.ok(!r.wroteEntry);
});

test("collect: when space runs out, pictures from earlier nights are left out first", () => {
  // What happened to Gemini on December 22, 2026: its old pictures nearly
  // filled the limit, and the web page it had built was left out.
  const entries = tmp();
  const picture = (n: number) => Buffer.concat([PNG, Buffer.alloc(300 - PNG.length, n)]);
  put(entries, "2026-11-30/gemini/meta.json", JSON.stringify({ agent: "gemini" }));
  for (const n of [1, 2, 3]) put(entries, `2026-11-30/gemini/images/a-old${n}.png`, picture(n));
  const ws = path.join(tmp(), "workspace");
  const start = prepareWorkspace({ entriesDir: entries, agent: "gemini", night: "2026-12-01", workspace: ws });
  put(ws, "images/a-old2.png", picture(9)); // repainted tonight, so it counts as new
  put(ws, "images/z-new.png", picture(4));
  put(ws, "index.html", Buffer.alloc(200));
  put(ws, "make.py", Buffer.alloc(100));

  const out = path.join(tmp(), "out");
  const r = collectWorkspace({ ...start, workspace: ws, out, maxBytes: 1000, imageExtensions: ["png"] });
  assert.ok(exists(out, "files/index.html") && exists(out, "files/make.py"));
  assert.deepEqual(fs.readdirSync(path.join(out, "images")).sort(), ["a-old2.png", "z-new.png"]);
  assert.deepEqual(r.skipped.map((s) => s.path), ["images/a-old1.png", "images/a-old3.png"]);
});

test("collect: one huge file doesn't push out tonight's pictures", () => {
  const ws = tmp();
  const MB = 1024 * 1024;
  put(ws, "data.bin", Buffer.alloc(2 * MB));
  put(ws, "images/new.png", Buffer.concat([PNG, Buffer.alloc(MB)]));
  const out = path.join(tmp(), "out");
  const r = collectWorkspace({ workspace: ws, out, manifest: {}, maxBytes: 2.5 * MB, imageExtensions: ["png"] });
  assert.equal(r.images, 1);
  assert.deepEqual(r.skipped.map((s) => s.path), ["data.bin"]);
});

test("copyLog keeps the start and end of a very long log, whole lines only", () => {
  const dir = tmp();
  const lines = Array.from({ length: 2000 }, (_, i) => JSON.stringify({ n: i, pad: "x".repeat(40) }));
  put(dir, "raw.jsonl", lines.join("\n") + "\n");
  const r = copyLog(path.join(dir, "raw.jsonl"), path.join(dir, "log.jsonl"), 20_000);
  assert.ok(r.truncated);
  const kept = read(dir, "log.jsonl").trim().split("\n");
  for (const l of kept) JSON.parse(l); // every line is still valid JSON
  assert.equal(JSON.parse(kept[0]).n, 0);
  assert.equal(JSON.parse(kept.at(-1)!).n, 1999);
  assert.ok(kept.some((l) => l.includes("harness_note")));
});

// ---------- reading the log and writing meta.json ----------

const line = (o: unknown) => JSON.stringify(o);
const assistant = (id: string, model: string, usage: object, parent: string | null = null) =>
  line({ type: "assistant", parent_tool_use_id: parent, message: { id, model, content: [], usage } });

const finishedLog = [
  line({ type: "system", subtype: "init", claude_code_version: "2.1.332", model: "claude-sonnet-5-5" }),
  assistant("m1", "claude-sonnet-5-5", { input_tokens: 10, output_tokens: 5 }),
  assistant("m1", "claude-sonnet-5-5", { input_tokens: 10, output_tokens: 7 }),
  assistant("m2", "claude-haiku-5-5", { input_tokens: 3, output_tokens: 1 }, "toolu_1"),
  line({
    type: "result",
    subtype: "success",
    total_cost_usd: 1.234,
    num_turns: 12,
    modelUsage: {
      "claude-sonnet-5-5": { inputTokens: 100, outputTokens: 50, cacheReadInputTokens: 1000, cacheCreationInputTokens: 200, webSearchRequests: 2 },
      "claude-haiku-5-5": { inputTokens: 10, outputTokens: 5, cacheReadInputTokens: 0, cacheCreationInputTokens: 0, webSearchRequests: 0 },
    },
  }),
].join("\n");

test("summarizeClaudeLog reads the version, model, and Claude Code's own totals", () => {
  const s = summarizeClaudeLog(finishedLog + "\nnot json\n");
  assert.equal(s.cliVersion, "2.1.332");
  assert.equal(s.modelId, "claude-sonnet-5-5");
  assert.deepEqual(s.modelsUsed, ["claude-haiku-5-5", "claude-sonnet-5-5"]);
  assert.equal(s.result?.costUsd, 1.234);
  assert.deepEqual(s.result?.tokens, { input: 110, output: 55, cacheRead: 1000, cacheWrite: 200, cacheWrite5m: 0, cacheWrite1h: 0 });
  assert.equal(s.result?.webSearches, 2);
  // Repeated lines for the same reply are counted once (the last one).
  assert.equal(s.messageTokens["claude-sonnet-5-5"].output, 7);
});

test("a cut-off run gets an estimated cost from its replies", () => {
  const s = summarizeClaudeLog(
    assistant("m1", "claude-sonnet-5-5", {
      input_tokens: 1_000_000,
      output_tokens: 100_000,
      cache_read_input_tokens: 1_000_000,
      cache_creation_input_tokens: 1_000_000,
      cache_creation: { ephemeral_5m_input_tokens: 0, ephemeral_1h_input_tokens: 1_000_000 },
    }),
  );
  assert.equal(s.result, null);
  // 2 + 1 + 0.1 + 4 dollars
  assert.equal(estimateCost(s.messageTokens, claude.pricing_usd_per_million_tokens), 7.1);
  assert.equal(estimateCost({ unknown: s.messageTokens["claude-sonnet-5-5"] }, claude.pricing_usd_per_million_tokens), null);
});

test("decideStatus", () => {
  const ok = summarizeClaudeLog(finishedLog);
  const none = summarizeClaudeLog("");
  const base = { durationSeconds: 100, timeLimitMinutes: 20 };
  assert.equal(decideStatus({ ...base, exitCode: 0, summary: ok }), "completed");
  assert.equal(decideStatus({ ...base, exitCode: 124, summary: ok }), "timed_out");
  assert.equal(decideStatus({ ...base, exitCode: 137, summary: ok }), "failed");
  assert.equal(decideStatus({ exitCode: 137, durationSeconds: 1300, timeLimitMinutes: 20, summary: ok }), "timed_out");
  assert.equal(decideStatus({ ...base, exitCode: 1, summary: ok }), "failed");
  assert.equal(decideStatus({ ...base, exitCode: 1, summary: none }), "harness_error");
  assert.equal(decideStatus({ ...base, exitCode: 125, summary: ok }), "harness_error");
  assert.equal(decideStatus({ ...base, exitCode: null, summary: ok }), "harness_error");
  const capped = summarizeClaudeLog(line({ type: "result", subtype: "error_max_budget_usd", total_cost_usd: 3.1 }));
  assert.equal(decideStatus({ ...base, exitCode: 1, summary: capped }), "budget_cap");
});

const emptyCollect = { wroteEntry: true, images: 0, files: 2, bytes: 10, skipped: [], skippedCount: 0 };

test("buildMeta records facts from the harness and the log", () => {
  const meta = buildMeta({
    agent: claude,
    promptVersion: 1,
    timeLimitMinutes: 20,
    startedAt: "2026-12-04T08:07:00Z",
    endedAt: "2026-12-04T08:21:30Z",
    exitCode: 0,
    runUrl: "https://github.com/o/r/actions/runs/1",
    test: false,
    summary: summarizeClaudeLog(finishedLog),
    collect: emptyCollect,
    givenBack: [{ path: "index.html", from: "2026-12-01" }],
    logTruncated: false,
    secretsRedacted: 0,
    redactedFiles: [],
    stderrTail: "",
  });
  assert.equal(meta.status, "completed");
  assert.deepEqual(meta.given_back, [{ path: "index.html", from: "2026-12-01" }]);
  assert.equal(meta.duration_seconds, 870);
  assert.equal(meta.model_id, "claude-sonnet-5-5");
  assert.equal(meta.cli_version, "2.1.332");
  assert.equal(meta.cost_usd, 1.234);
  assert.equal(meta.cost_source, "cli");
  assert.deepEqual(meta.usage, { input_tokens: 110, output_tokens: 55, cache_read_tokens: 1000, cache_write_tokens: 200, web_searches: 2 });
  assert.equal(meta.sample, undefined);
  assert.equal(meta.harness_note, undefined);
});

test("buildMeta marks test runs as samples", () => {
  const meta = buildMeta({
    agent: claude,
    promptVersion: 1,
    timeLimitMinutes: 2,
    startedAt: "2026-12-04T08:07:00Z",
    endedAt: "2026-12-04T08:07:05Z",
    exitCode: 0,
    test: true,
    summary: summarizeClaudeLog(""),
    collect: emptyCollect,
    logTruncated: false,
    secretsRedacted: 3,
    redactedFiles: ["log.jsonl"],
    stderrTail: "",
  });
  assert.equal(meta.sample, true);
  assert.equal(meta.test_run, true);
  assert.equal(meta.secrets_redacted, 3);
});

// ---------- Codex and Gemini logs ----------

const codex: AgentConfig = {
  id: "codex",
  display_name: "ChatGPT",
  cli: "Codex CLI",
  cli_version: "0.173.0",
  model_id: "gpt-6.2-sol",
  pricing_usd_per_million_tokens: { "gpt-6.2-sol": { input: 2, output: 10, cache_read: 0.1, cache_write: 2.5 } },
};
const gemini: AgentConfig = {
  id: "gemini",
  display_name: "Gemini",
  cli: "Gemini CLI",
  cli_version: "0.72.0",
  model_id: "gemini-3.8-flash",
  pricing_usd_per_million_tokens: {
    "gemini-3.8-flash": [
      { input: 0.75, output: 3.75, cache_read: 0.075 },
      { from: "2027-01-01", input: 1.5, output: 7.5, cache_read: 0.15 },
    ],
  },
};
const codexLog = [
  line({ type: "thread.started", thread_id: "t1" }),
  line({ type: "turn.started" }),
  line({ type: "item.completed", item: { id: "i1", type: "agent_message", text: "Hello" } }),
  line({ type: "item.completed", item: { id: "i2", type: "web_search", query: "tides" } }),
];
const codexRollout = [
  line({ timestamp: "t", type: "session_meta", payload: { id: "t1", cli_version: "0.173.0", cwd: "/workspace" } }),
  line({ timestamp: "t", type: "turn_context", payload: { cwd: "/workspace", approval_policy: "never", model: "gpt-6.2-sol" } }),
  line({ timestamp: "t", type: "event_msg", payload: { type: "token_count", info: { total_token_usage: { input_tokens: 400_000, cached_input_tokens: 300_000, output_tokens: 10_000, reasoning_output_tokens: 4000, total_tokens: 410_000 } } } }),
  line({ timestamp: "t", type: "event_msg", payload: { type: "token_count", info: { total_token_usage: { input_tokens: 1_000_000, cached_input_tokens: 800_000, cache_write_input_tokens: 100_000, output_tokens: 50_000, reasoning_output_tokens: 20_000, total_tokens: 1_050_000 } } } }),
].join("\n");

test("Codex: a run that finished reports its tokens in the log", () => {
  const s = summarizeLog(codex, [...codexLog, line({ type: "turn.completed", usage: { input_tokens: 1000, cached_input_tokens: 600, output_tokens: 100, reasoning_output_tokens: 40 } })].join("\n"), {
    rollouts: [codexRollout],
  });
  assert.equal(s.result?.subtype, "success");
  assert.equal(s.result?.webSearches, 1);
  assert.equal(s.assistantMessages, 2);
  assert.equal(s.modelId, "gpt-6.2-sol");
  assert.equal(s.cliVersion, "0.173.0");
  // input excludes the cached part, which is priced separately
  assert.deepEqual(s.result?.tokens, { input: 400, output: 100, cacheRead: 600, cacheWrite: 0, cacheWrite5m: 0, cacheWrite1h: 0 });
});

test("Codex: a run the time limit stopped gets its tokens from the session record", () => {
  const s = summarizeLog(codex, codexLog.join("\n"), { rollouts: [codexRollout, "not json\n{\"broken\":"] });
  assert.equal(s.result, null);
  // the largest running total wins: 100k fresh input, 800k cached, 100k cache writes, 50k output
  assert.deepEqual(s.messageTokens["gpt-6.2-sol"], { input: 100_000, output: 50_000, cacheRead: 800_000, cacheWrite: 100_000, cacheWrite5m: 0, cacheWrite1h: 0 });
  assert.equal(estimateCost(s.messageTokens, codex.pricing_usd_per_million_tokens, "2026-12-04"), 1.03);
  const meta = buildMeta({
    agent: codex, promptVersion: 1, timeLimitMinutes: 20, startedAt: "2026-12-04T08:07:00Z", endedAt: "2026-12-04T08:28:00Z",
    exitCode: 124, test: false, summary: s, collect: emptyCollect, logTruncated: false, secretsRedacted: 0, redactedFiles: [], stderrTail: "",
  });
  assert.equal(meta.status, "timed_out");
  assert.equal(meta.cost_usd, 1.03);
  assert.equal(meta.cost_source, "estimated");
  assert.equal(meta.model_id, "gpt-6.2-sol");
});

test("Codex: with no session record the model stays unrecorded, never guessed", () => {
  const s = summarizeLog(codex, codexLog.join("\n"));
  assert.equal(s.modelId, null);
  assert.deepEqual(s.messageTokens, {});
});

const geminiLog = [
  line({ type: "init", timestamp: "t", session_id: "s", model: "gemini-3.8-flash" }),
  line({ type: "message", timestamp: "t", role: "user", content: "the prompt" }),
  line({ type: "message", timestamp: "t", role: "assistant", content: "Hel", delta: true }),
  line({ type: "message", timestamp: "t", role: "assistant", content: "lo", delta: true }),
  line({ type: "tool_use", timestamp: "t", tool_name: "google_web_search", tool_id: "1", parameters: { query: "x" } }),
  line({
    type: "result",
    timestamp: "t",
    status: "success",
    stats: {
      total_tokens: 1_330_000, input_tokens: 1_100_000, output_tokens: 100_000, cached: 600_000, input: 500_000, duration_ms: 1, tool_calls: 1,
      models: {
        "gemini-3.8-flash": { total_tokens: 1_300_000, input_tokens: 1_000_000, output_tokens: 100_000, cached: 600_000, input: 400_000 },
        "gemini-3.5-flash-lite": { total_tokens: 30_000, input_tokens: 100_000, output_tokens: 0, cached: 0, input: 100_000 },
      },
    },
  }),
].join("\n");

test("Gemini: tokens per model, with thinking counted as output", () => {
  const s = summarizeLog(gemini, geminiLog);
  assert.equal(s.modelId, "gemini-3.8-flash");
  assert.deepEqual(s.modelsUsed, ["gemini-3.5-flash-lite", "gemini-3.8-flash"]);
  assert.equal(s.result?.subtype, "success");
  assert.equal(s.result?.webSearches, 1);
  // total 1.3M minus 1.0M prompt = 300k output (100k reply + 200k thinking)
  assert.deepEqual(s.messageTokens["gemini-3.8-flash"], { input: 400_000, output: 300_000, cacheRead: 600_000, cacheWrite: 0, cacheWrite5m: 0, cacheWrite1h: 0 });
});

test("Gemini: prices change on the date given, and unknown models are named, not guessed", () => {
  const only = (s: ReturnType<typeof summarizeLog>) => ({ "gemini-3.8-flash": s.messageTokens["gemini-3.8-flash"] });
  const s = summarizeLog(gemini, geminiLog);
  // 0.4M × 0.75 + 0.3M × 3.75 + 0.6M × 0.075 = 1.47; doubled from January
  assert.equal(estimateCost(only(s), gemini.pricing_usd_per_million_tokens, "2026-12-31"), 1.47);
  assert.equal(estimateCost(only(s), gemini.pricing_usd_per_million_tokens, "2027-01-01"), 2.94);
  assert.equal(priceFor(gemini.pricing_usd_per_million_tokens, "gemini-3.8-flash", "2027-03-01")?.input, 1.5);
  assert.equal(estimateCost(s.messageTokens, gemini.pricing_usd_per_million_tokens, "2026-12-31"), null);
  assert.deepEqual(unpricedModels(s.messageTokens, gemini.pricing_usd_per_million_tokens, "2026-12-31"), ["gemini-3.5-flash-lite"]);
  const meta = buildMeta({
    agent: gemini, promptVersion: 1, timeLimitMinutes: 20, startedAt: "2026-12-04T08:07:00Z", endedAt: "2026-12-04T08:10:00Z",
    exitCode: 0, test: false, summary: s, collect: emptyCollect, logTruncated: false, secretsRedacted: 0, redactedFiles: [], stderrTail: "",
    installedCliVersion: "0.72.0",
  });
  assert.equal(meta.cost_usd, null);
  assert.deepEqual(meta.unpriced_models, ["gemini-3.5-flash-lite"]);
  assert.equal(meta.cli_version, "0.72.0");
});

test("Gemini: a rejected key is the harness's problem, not the AI's", () => {
  const s = summarizeLog(gemini, line({ type: "result", timestamp: "t", status: "error", error: { type: "Error", message: "API key not valid" }, stats: { models: {} } }));
  assert.equal(decideStatus({ exitCode: 1, durationSeconds: 3, timeLimitMinutes: 20, summary: s }), "harness_error");
});

// ---------- publishing ----------

function repoWithArtifact(withArtifact: boolean) {
  const repo = tmp();
  fs.mkdirSync(path.join(repo, "entries"));
  const artifacts = tmp();
  if (withArtifact) {
    const a = path.join(artifacts, "entry-claude");
    put(a, "meta.json", JSON.stringify({ agent: "someone-else", status: "completed", secrets_redacted: 0, wrote_entry: true }));
    put(a, "ENTRY.md", "# Hello @octocat\n\nA leftover token: " + "gh" + "p_" + "B2".repeat(18));
    put(a, "log.jsonl", "{}\n");
    put(a, "images/ok.svg", SVG);
    put(a, "images/bad.svg", "<html>not an svg</html>");
    put(a, "files/a.txt", "fine");
    put(a, "unexpected.sh", "echo hi");
  }
  return { repo, artifacts };
}

const publishArgs = (repo: string, artifacts: string, test = false) => ({
  repoRoot: repo,
  night: "2026-12-04",
  agents: [claude],
  artifactsDir: artifacts,
  test,
  promptVersion: 1,
  timeLimitMinutes: 20,
  maxEntryBytes: 1024 * 1024,
  maxLogBytes: 1024 * 1024,
  imageExtensions: ["png", "svg"],
});

test("publish places a checked entry and scans it a second time", () => {
  const { repo, artifacts } = repoWithArtifact(true);
  const [r] = publishNight(publishArgs(repo, artifacts));
  const dest = path.join(repo, "entries", "2026-12-04", "claude");
  assert.equal(r.problem, null);
  assert.equal(r.secondScanHits, 1);
  assert.match(read(dest, "ENTRY.md"), /\[REDACTED\]/);
  assert.ok(exists(dest, "images/ok.svg"));
  assert.ok(!exists(dest, "images/bad.svg"));
  assert.ok(!exists(dest, "unexpected.sh"));
  const meta = JSON.parse(read(dest, "meta.json"));
  assert.equal(meta.agent, "claude", "the agent name comes from the harness, not the upload");
  assert.equal(meta.secrets_redacted, 1);
  // Nothing the AI wrote (like an @mention) goes into the pull request text.
  const { title, body } = pullRequestText("2026-12-04", [r], false);
  assert.equal(title, "Night of December 4, 2026");
  assert.ok(!body.includes("octocat"));
  assert.match(body, /1 found and replaced/);
});

test("publish still records a night when nothing was collected", () => {
  const { repo, artifacts } = repoWithArtifact(false);
  const [r] = publishNight(publishArgs(repo, artifacts, true));
  const meta = JSON.parse(read(path.join(repo, "entries", "2026-12-04", "claude"), "meta.json"));
  assert.equal(meta.status, "harness_error");
  assert.equal(meta.sample, true);
  assert.ok(r.problem);
  assert.match(pullRequestText("2026-12-04", [r], true).title, /^\[Test run/);
});

test("publish refuses to overwrite an existing entry", () => {
  const { repo, artifacts } = repoWithArtifact(true);
  put(repo, "entries/2026-12-04/claude/meta.json", "{}");
  assert.throws(() => publishNight(publishArgs(repo, artifacts)), /already exists/);
  // Crashes and timeouts are the AI's own night: never replaced.
  put(repo, "entries/2026-12-04/claude/meta.json", JSON.stringify({ status: "failed" }));
  assert.throws(() => publishNight(publishArgs(repo, artifacts)), /already exists/);
});

test("a re-run replaces a run that never got to work, and says so", () => {
  const { repo, artifacts } = repoWithArtifact(true);
  const old = path.join(repo, "entries", "2026-12-04", "claude");
  put(old, "meta.json", JSON.stringify({ status: "harness_error", run_url: "https://example.test/run/1" }));
  put(old, "stale.txt", "from the first try");
  assert.ok(isReplaceable(old));
  const [r] = publishNight(publishArgs(repo, artifacts));
  assert.equal(r.replaced, true);
  assert.ok(!exists(old, "stale.txt"), "nothing from the earlier record is left behind");
  assert.ok(exists(old, "ENTRY.md"));
  const meta = JSON.parse(read(old, "meta.json"));
  assert.equal(meta.replaced_earlier_run, "https://example.test/run/1");
  assert.match(pullRequestText("2026-12-04", [r], false).body, /second attempt at this night/);
});

// ---------- which AIs a run starts ----------

/** A stand-in for GitHub: branch name → folders under entries/<night>/. */
const fakeBranches = (branches: Record<string, string[]>): BranchReader => ({
  async branches(prefix) {
    return Object.keys(branches).filter((b) => b.startsWith(prefix));
  },
  async foldersIn(branch) {
    return branches[branch] ?? [];
  },
});

test("nightInBranches finds AIs whose night is waiting in a branch, earliest run first", async () => {
  const found = await nightInBranches(
    "2026-12-06",
    fakeBranches({
      "night/2026-12-06-run16": ["claude", "codex"],
      "night/2026-12-06-run9": ["claude"],
      "night/2026-12-05-run15": ["gemini"], // another night
      "test/2026-12-06-run17": ["gemini"], // a test run doesn't count
    }),
  );
  assert.deepEqual(Object.fromEntries(found), {
    claude: "night/2026-12-06-run9",
    codex: "night/2026-12-06-run16",
  });
  await assert.rejects(nightInBranches("2026-12-06/../x", fakeBranches({})), /Not a valid date/);
});

test("planNight: a scheduled run leaves out AIs that already have the night, merged or waiting", () => {
  const repo = tmp();
  put(repo, "entries/2026-12-06/claude/meta.json", JSON.stringify({ status: "completed" }));
  const plan = planNight({
    agents: [claude, codex, gemini],
    night: "2026-12-06",
    entriesDir: path.join(repo, "entries"),
    inBranches: new Map([["codex", "night/2026-12-06-run16"]]),
    skipExisting: true,
  });
  assert.deepEqual(
    plan.run.map((a) => a.id),
    ["gemini"],
  );
  assert.match(plan.notes.join("\n"), /Skipping claude: entries\/2026-12-06\/claude already exists/);
  assert.match(plan.notes.join("\n"), /Skipping codex: .*night\/2026-12-06-run16/);

  // An earlier run already made the whole night: nothing to do.
  const none = planNight({
    agents: [claude, codex],
    night: "2026-12-06",
    entriesDir: path.join(repo, "entries"),
    inBranches: new Map([["codex", "night/2026-12-06-run16"]]),
    skipExisting: true,
  });
  assert.equal(none.run.length, 0);
});

test("planNight: a run started by hand refuses a night that's waiting in a pull request", () => {
  const repo = tmp();
  const args = {
    agents: [claude, codex, gemini],
    night: "2026-12-06",
    entriesDir: path.join(repo, "entries"),
    skipExisting: false,
  };
  assert.deepEqual(
    planNight({ ...args, inBranches: new Map() }).run.map((a) => a.id),
    ["claude", "codex", "gemini"],
  );
  assert.throws(
    () => planNight({ ...args, inBranches: new Map([["gemini", "night/2026-12-06-run16"]]) }),
    /gemini already has the night of 2026-12-06: it's in the branch night\/2026-12-06-run16/,
  );
});

test("planNight: on main, only a run that never got to work can be redone, even if its branch is still there", () => {
  const repo = tmp();
  const args = {
    agents: [claude],
    night: "2026-12-06",
    entriesDir: path.join(repo, "entries"),
    // The merged night's branch isn't deleted, and holds the same entry.
    inBranches: new Map([["claude", "night/2026-12-06-run16"]]),
    skipExisting: false,
  };
  put(repo, "entries/2026-12-06/claude/meta.json", JSON.stringify({ status: "harness_error" }));
  const plan = planNight(args);
  assert.deepEqual(
    plan.run.map((a) => a.id),
    ["claude"],
  );
  assert.match(plan.notes[0], /Re-running claude/);

  put(repo, "entries/2026-12-06/claude/meta.json", JSON.stringify({ status: "timed_out" }));
  assert.throws(() => planNight(args), /entries\/2026-12-06\/claude already exists/);
});

/** A stand-in for fetch that answers from a list and records what was asked. */
function fakeFetch(answers: Array<{ status: number; body?: unknown } | Error>) {
  const calls: Array<{ url: string; auth: string }> = [];
  const fn = (async (url: string | URL | Request, init?: RequestInit) => {
    calls.push({ url: String(url), auth: new Headers(init?.headers).get("authorization") ?? "" });
    const next = answers.shift();
    if (!next) throw new Error("no more answers");
    if (next instanceof Error) throw next;
    return new Response(next.body === undefined ? null : JSON.stringify(next.body), { status: next.status });
  }) as typeof fetch;
  return { fn, calls };
}

test("githubBranchReader asks GitHub for the night's branches and the AI folders in them", async () => {
  const { fn, calls } = fakeFetch([
    { status: 200, body: [{ ref: "refs/heads/night/2026-12-06-run16" }] },
    {
      status: 200,
      body: [
        { name: "claude", type: "dir" },
        { name: "codex", type: "dir" },
        { name: "notes.txt", type: "file" },
      ],
    },
    { status: 404, body: { message: "Not Found" } },
  ]);
  const reader = githubBranchReader({ repo: "owner/repo", token: "t0ken", fetchFn: fn, retryDelayMs: 0 });
  assert.deepEqual(await reader.branches("night/2026-12-06-run"), ["night/2026-12-06-run16"]);
  assert.deepEqual(await reader.foldersIn("night/2026-12-06-run16", "2026-12-06"), ["claude", "codex"]);
  // A branch without that night's folder.
  assert.deepEqual(await reader.foldersIn("night/2026-12-06-run17", "2026-12-06"), []);
  assert.equal(calls[0].url, "https://api.github.com/repos/owner/repo/git/matching-refs/heads/night/2026-12-06-run");
  assert.equal(
    calls[1].url,
    "https://api.github.com/repos/owner/repo/contents/entries/2026-12-06?ref=night%2F2026-12-06-run16",
  );
  assert.equal(calls[0].auth, "Bearer t0ken");
});

test("githubBranchReader retries a passing problem, but never guesses when GitHub can't answer", async () => {
  const flaky = fakeFetch([new Error("socket hang up"), { status: 502 }, { status: 200, body: [] }]);
  const reader = githubBranchReader({ repo: "owner/repo", token: "t", fetchFn: flaky.fn, retryDelayMs: 0 });
  assert.deepEqual(await reader.branches("night/2026-12-06-run"), []);
  assert.equal(flaky.calls.length, 3);

  const down = fakeFetch([{ status: 500 }, { status: 500 }, { status: 500 }]);
  const r2 = githubBranchReader({ repo: "owner/repo", token: "t", fetchFn: down.fn, retryDelayMs: 0 });
  await assert.rejects(r2.branches("night/2026-12-06-run"), /Couldn't check GitHub .*500/);

  // A refused token won't get better by asking again.
  const refused = fakeFetch([{ status: 403 }]);
  const r3 = githubBranchReader({ repo: "owner/repo", token: "t", fetchFn: refused.fn, retryDelayMs: 0 });
  await assert.rejects(r3.branches("night/2026-12-06-run"), /403/);
  assert.equal(refused.calls.length, 1);

  assert.throws(() => githubBranchReader({ repo: "owner/repo", token: "" }), /token is needed/);
  assert.throws(() => githubBranchReader({ repo: "not a repo", token: "t" }), /Not a repository name/);
});
