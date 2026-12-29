// Command-line entry points used by .github/workflows/nightly.yml.
//
//   node harness/cli.ts setup     --agents claude,codex,gemini [--only codex,...] [--night YYYY-MM-DD] [--scheduled] [--skip-existing] [--test]
//                                 (reads GITHUB_REPOSITORY and GITHUB_TOKEN to look for nights waiting in a pull request)
//   node harness/cli.ts prepare   --agent ID --night D --workspace W --state S [--test]
//   node harness/cli.ts collect   --agent ID --workspace W --state S --out O [--test]
//   node harness/cli.ts publish   --agents claude,codex,gemini --night D --artifacts A --state S [--test]
//
// These print counts and short status lines only. They never print what an
// AI wrote, because GitHub Actions logs on a public repository are public.

import fs from "node:fs";
import path from "node:path";
import { parseArgs } from "node:util";
import { collectWorkspace, copyLog, tailText } from "./lib/collect.ts";
import { isValidAgentId, isValidDate, readJson, walk, writeJson } from "./lib/files.ts";
import { buildMeta, summarizeLog, type AgentConfig } from "./lib/meta.ts";
import {
  fillPrompt,
  nightFor,
  prepareWorkspace,
  type GiveBack,
  type GivenBack,
  type JournalManifest,
} from "./lib/prepare.ts";
import { githubBranchReader, nightInBranches, planNight } from "./lib/plan.ts";
import { publishNight, pullRequestText } from "./lib/publish.ts";
import { REDACTED, redactDir, redactText } from "./lib/redact.ts";

const ROOT = path.resolve(import.meta.dirname, "..");

type HarnessConfig = {
  time_limit_minutes: number;
  per_run_budget_usd: number;
  max_entry_mb: number;
  max_log_mb: number;
  allowed_image_extensions: string[];
  timezone: string;
  /** A scheduled run that GitHub starts before this hour (local time) still
   *  counts for the previous evening's night. */
  scheduled_run_cutoff_hour?: number;
};

/** Test runs use a short time limit so a "timeout" test doesn't take 20 minutes. */
const TEST_TIME_LIMIT_MINUTES = 2;

const config = () => readJson<HarnessConfig>(path.join(ROOT, "harness", "config.json"));
const promptVersion = () => readJson<{ version: number }>(path.join(ROOT, "prompts", "prompt.json")).version;
const timeLimit = (test: boolean) => (test ? TEST_TIME_LIMIT_MINUTES : config().time_limit_minutes);

function loadAgent(id: string): AgentConfig {
  if (!isValidAgentId(id)) throw new Error(`Bad agent id: ${id}`);
  return readJson<AgentConfig>(path.join(ROOT, "agents", `${id}.json`));
}

/**
 * Codex's session record files, copied out of the box after the run by
 * run-agent.sh. The AI could have changed them, so they're read with care:
 * no shortcuts, and size limits. Only numbers are taken from them.
 */
function readRollouts(dir: string): string[] {
  if (!fs.existsSync(dir)) return [];
  const MAX_FILE = 50 * 1024 * 1024;
  let budget = 200 * 1024 * 1024;
  const out: string[] = [];
  for (const f of walk(dir, { skipGenerated: false, maxEntries: 5000 }).files) {
    if (!f.rel.endsWith(".jsonl") || f.size > MAX_FILE || f.size > budget) continue;
    budget -= f.size;
    out.push(fs.readFileSync(f.abs, "utf8"));
  }
  return out;
}

/** The first line of a small text file, if it looks like a version number. */
function readVersion(file: string): string | null {
  if (!fs.existsSync(file) || fs.statSync(file).size > 1000) return null;
  const m = fs.readFileSync(file, "utf8").match(/\d+\.\d+\.\d+[\w.+-]*/);
  return m ? m[0] : null;
}

function setOutput(values: Record<string, string | number>) {
  const lines = Object.entries(values).map(([k, v]) => `${k}=${v}`);
  for (const l of lines) console.log(l);
  if (process.env.GITHUB_OUTPUT) fs.appendFileSync(process.env.GITHUB_OUTPUT, lines.join("\n") + "\n");
}

const { positionals, values } = parseArgs({
  allowPositionals: true,
  options: {
    agent: { type: "string" },
    agents: { type: "string" },
    only: { type: "string" },
    scheduled: { type: "boolean", default: false },
    "skip-existing": { type: "boolean", default: false },
    night: { type: "string" },
    workspace: { type: "string" },
    state: { type: "string" },
    out: { type: "string" },
    artifacts: { type: "string" },
    test: { type: "boolean", default: false },
  },
});
const test = values.test ?? false;
const need = (name: keyof typeof values): string => {
  const v = values[name];
  if (typeof v !== "string" || !v) throw new Error(`Missing --${name}`);
  return v;
};

/**
 * Which AIs run tonight: all of `--agents`, or only those named in `--only`
 * (used to add or re-run one AI for a night). Kept in the order of --agents.
 */
function pickAgents(): AgentConfig[] {
  const all = need("agents").split(",").map((s) => s.trim());
  const only = (values.only ?? "")
    .split(",")
    .map((s) => s.trim().toLowerCase())
    .filter(Boolean);
  for (const id of only) {
    if (!all.includes(id)) throw new Error(`Unknown AI "${id}". Choose from: ${all.join(", ")}.`);
  }
  const ids = only.length ? all.filter((id) => only.includes(id)) : all;
  return ids.map(loadAgent);
}

async function setup() {
  const c = config();
  const now = new Date();
  // GitHub sometimes starts the 1:07 a.m. scheduled run hours late, so a
  // scheduled run keeps counting for the previous evening until a later hour.
  // A run started by hand switches to tonight at noon.
  const cutoffHour = values.scheduled ? (c.scheduled_run_cutoff_hour ?? 12) : 12;
  const night = values.night?.trim() || nightFor(now, c.timezone, cutoffHour);
  if (!isValidDate(night)) throw new Error(`Not a valid date: ${night}`);
  if (values.scheduled) {
    const started = new Intl.DateTimeFormat("en-US", { timeZone: c.timezone, timeStyle: "short" }).format(now);
    console.log(`Scheduled run started at ${started} (${c.timezone}): the night of ${night}.`);
  }
  // A night an earlier run already made may not be merged yet: look for it in
  // the night/<date>-run<N> branches too. The workflow runs on a schedule
  // several times a night, and this is how the later runs know to stop.
  const reader = githubBranchReader({
    repo: process.env.GITHUB_REPOSITORY ?? "",
    token: process.env.GITHUB_TOKEN ?? "",
    apiUrl: process.env.GITHUB_API_URL,
  });
  const inBranches = await nightInBranches(night, reader);
  const { run: agents, notes } = planNight({
    agents: pickAgents(),
    night,
    entriesDir: path.join(ROOT, "entries"),
    inBranches,
    skipExisting: values["skip-existing"] ?? false,
  });
  for (const note of notes) console.log(note);
  if (agents.length === 0) {
    console.log(`Every AI already has the night of ${night}. Nothing to run.`);
    if (process.env.GITHUB_STEP_SUMMARY) {
      fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `Every AI already has the night of ${night}, so nothing ran.\n`);
    }
  }
  // One job per AI. Each job is given only the one secret named here. With
  // nothing to run, the workflow skips those jobs (see "if:" in nightly.yml);
  // the placeholder only keeps the job list valid.
  const placeholder = { agent: "none", name: "Nothing to run", secret: "NONE", test_key_prefix: "none" };
  const matrix = {
    include: agents.length === 0 ? [placeholder] : agents.map((a) => {
      const secret = a.secret_name ?? "";
      const prefix = a.test_key_prefix ?? "";
      if (!/^[A-Z][A-Z0-9_]*$/.test(secret)) throw new Error(`agents/${a.id}.json needs secret_name`);
      if (!/^[A-Za-z0-9_-]+$/.test(prefix)) throw new Error(`agents/${a.id}.json needs test_key_prefix`);
      return { agent: a.id, name: a.display_name, secret, test_key_prefix: prefix };
    }),
  };
  const limit = timeLimit(test);
  setOutput({
    night,
    agents: agents.map((a) => a.id).join(","),
    matrix: JSON.stringify(matrix),
    time_limit_minutes: limit,
    time_limit_seconds: limit * 60,
    budget_usd: c.per_run_budget_usd,
    // Backstop for the whole agent job: the time limit plus room to build the
    // sandbox, collect and upload.
    job_timeout_minutes: limit + 25,
  });
}

function prepare() {
  const agent = loadAgent(need("agent"));
  const night = need("night");
  const state = need("state");
  const report = prepareWorkspace({
    entriesDir: path.join(ROOT, "entries"),
    agent: agent.id,
    night,
    workspace: need("workspace"),
    giveBack: readJson<GiveBack[]>(path.join(ROOT, "harness", "give-back.json")),
  });
  fs.mkdirSync(state, { recursive: true });
  writeJson(path.join(state, "manifest.json"), report.manifest);
  writeJson(path.join(state, "restored-pictures.json"), report.restoredPictures);
  writeJson(path.join(state, "given-back.json"), report.givenBack);
  const template = fs.readFileSync(path.join(ROOT, "prompts", "nightly.md"), "utf8");
  fs.writeFileSync(path.join(state, "prompt.txt"), fillPrompt(template, timeLimit(test), night));
  console.log(
    `Workspace ready: ${report.journalEntries} journal entries, ${report.restoredFiles} files restored` +
      (report.restoredFrom ? ` from ${report.restoredFrom}.` : " (first night).") +
      (report.givenBack.length ? ` ${report.givenBack.length} lost files put back.` : ""),
  );
}

function collect() {
  const c = config();
  const agent = loadAgent(need("agent"));
  const state = need("state");
  const out = need("out");
  if (fs.existsSync(out)) throw new Error("Output folder must not exist yet.");

  // Written by harness/sandbox/run-agent.sh.
  const run = fs.existsSync(path.join(state, "run.json"))
    ? readJson<{ started_at: string; ended_at: string; exit_code: number | null }>(path.join(state, "run.json"))
    : { started_at: new Date().toISOString(), ended_at: new Date().toISOString(), exit_code: null };

  const report = collectWorkspace({
    workspace: need("workspace"),
    out,
    manifest: readJson<JournalManifest>(path.join(state, "manifest.json")),
    restoredPictures: readJson<Record<string, string>>(path.join(state, "restored-pictures.json")),
    maxBytes: c.max_entry_mb * 1024 * 1024,
    imageExtensions: c.allowed_image_extensions,
  });
  const rawLog = path.join(state, "log.jsonl");
  const log = copyLog(rawLog, path.join(out, "log.jsonl"), c.max_log_mb * 1024 * 1024);
  const summary = summarizeLog(agent, fs.existsSync(rawLog) ? fs.readFileSync(rawLog, "utf8") : "", {
    rollouts: readRollouts(path.join(state, "agent-home")),
  });

  // Scrub everything before it can leave this machine.
  const secrets = [process.env.AGENT_SECRET ?? ""];
  const scan = redactDir(out, secrets);
  // The error output goes into meta.json, so what's found there counts too.
  const stderr = redactText(tailText(path.join(state, "stderr.txt"), 4000), secrets);
  const stderrTail = stderr.text;
  if (stderr.count > 0) {
    scan.total += stderr.count;
    scan.findings.push({ file: "meta.json (stderr_tail)", count: stderr.count, action: "replaced" });
  }

  const meta = buildMeta({
    agent,
    promptVersion: promptVersion(),
    timeLimitMinutes: timeLimit(test),
    startedAt: run.started_at,
    endedAt: run.ended_at,
    exitCode: run.exit_code,
    runUrl: process.env.RUN_URL,
    test,
    summary,
    collect: report,
    givenBack: readJson<GivenBack[]>(path.join(state, "given-back.json")),
    logTruncated: log.truncated,
    secretsRedacted: scan.total,
    redactedFiles: scan.findings.map((f) => f.file),
    stderrTail,
    installedCliVersion: readVersion(path.join(state, "cli-version.txt")),
  });
  const metaText = redactText(JSON.stringify(meta, null, 2), secrets).text;
  fs.writeFileSync(path.join(out, "meta.json"), metaText + "\n");

  console.log(
    `Collected: entry ${report.wroteEntry ? "written" : "missing"}, ${report.images} images, ` +
      `${report.files} files, ${report.skippedCount} items skipped. Status: ${meta.status}. ` +
      `Secret scan: ${scan.total ? `${scan.total} replaced with ${REDACTED}` : "nothing found"}.`,
  );
}

function publish() {
  const c = config();
  const night = need("night");
  if (!isValidDate(night)) throw new Error(`Not a valid date: ${night}`);
  const state = need("state");
  const agents = need("agents").split(",").map(loadAgent);
  const results = publishNight({
    repoRoot: ROOT,
    night,
    agents,
    artifactsDir: need("artifacts"),
    test,
    runUrl: process.env.RUN_URL,
    promptVersion: promptVersion(),
    timeLimitMinutes: timeLimit(test),
    maxEntryBytes: c.max_entry_mb * 1024 * 1024,
    maxLogBytes: c.max_log_mb * 1024 * 1024,
    imageExtensions: c.allowed_image_extensions,
  });
  const { title, body } = pullRequestText(night, results, test, process.env.RUN_URL);
  fs.mkdirSync(state, { recursive: true });
  fs.writeFileSync(path.join(state, "pr-title.txt"), title);
  fs.writeFileSync(path.join(state, "pr-body.md"), body);
  for (const r of results) {
    console.log(
      `${r.agent.display_name}: ${r.meta.status}` +
        (r.problem ? ` (${r.problem})` : "") +
        (r.secondScanHits ? `, second scan replaced ${r.secondScanHits}` : ""),
    );
  }
}

const commands: Record<string, () => void | Promise<void>> = { setup, prepare, collect, publish };
const cmd = commands[positionals[0] ?? ""];
if (!cmd) {
  console.error(`Usage: node harness/cli.ts <${Object.keys(commands).join("|")}> [options]`);
  process.exit(2);
}
try {
  await cmd();
} catch (err) {
  console.error(`::error::${err instanceof Error ? err.message : String(err)}`);
  process.exit(1);
}
