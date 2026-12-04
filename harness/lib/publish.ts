// The publish job: takes each AI's collected output (already scrubbed once,
// in the AI's own job), checks it again, and places it under
// entries/<night>/<agent>/ for a pull request. This job never sees an API
// key, and never runs anything the AIs made.

import fs from "node:fs";
import path from "node:path";
import { formatCost, formatDate, formatDuration, statusLabel } from "../../lib/format.ts";
import { looksLikeImage } from "./collect.ts";
import { copyPlainFile, isPlainDir, isPlainFile, neverGotToWork, readJson, walk, writeJson } from "./files.ts";
import type { AgentConfig } from "./meta.ts";
import { redactDir } from "./redact.ts";

const TOP_LEVEL = new Set(["ENTRY.md", "meta.json", "log.jsonl", "images", "files"]);
const MAX_META_BYTES = 256 * 1024;

export type PublishResult = {
  agent: AgentConfig;
  meta: Record<string, unknown>;
  secondScanHits: number;
  problem: string | null;
  /** True when this replaced an earlier record of a run that never got to work. */
  replaced: boolean;
};

/**
 * Whether an existing entry folder may be replaced by a re-run: only when it
 * records a run that never got to work, so there's no AI work in it. Anything
 * the AI actually did, including crashes and timeouts, stays as it happened.
 */
export const isReplaceable = neverGotToWork;

/** Removes anything that isn't part of a normal entry. Returns a reason if the
 *  output can't be trusted at all. */
function tidy(dir: string, maxEntryBytes: number, maxLogBytes: number, imageExts: Set<string>): string | null {
  for (const name of fs.readdirSync(dir)) {
    if (!TOP_LEVEL.has(name)) fs.rmSync(path.join(dir, name), { recursive: true, force: true });
  }
  if (!isPlainFile(path.join(dir, "meta.json"))) return "meta.json is missing";
  if (fs.statSync(path.join(dir, "meta.json")).size > MAX_META_BYTES) return "meta.json is too large";

  const { files, truncated } = walk(dir, { skipGenerated: false });
  if (truncated) return "too many files";
  let contentBytes = 0;
  for (const f of files) {
    const parts = f.rel.split("/");
    if (parts[0] === "images") {
      const ext = path.extname(f.rel).slice(1).toLowerCase();
      if (parts.length !== 2 || !imageExts.has(ext) || !looksLikeImage(f.abs, ext)) {
        fs.rmSync(f.abs, { force: true });
        continue;
      }
    }
    if (f.rel === "log.jsonl") {
      if (f.size > maxLogBytes * 1.1) return "the log is larger than allowed";
    } else if (f.rel !== "meta.json") {
      contentBytes += f.size;
    }
  }
  if (contentBytes > maxEntryBytes * 1.05) return "the entry is larger than allowed";
  return null;
}

export function publishNight(opts: {
  repoRoot: string;
  night: string;
  agents: AgentConfig[];
  artifactsDir: string;
  test: boolean;
  runUrl?: string;
  promptVersion: number;
  timeLimitMinutes: number;
  maxEntryBytes: number;
  maxLogBytes: number;
  imageExtensions: string[];
}): PublishResult[] {
  const imageExts = new Set(opts.imageExtensions.map((e) => e.toLowerCase()));
  const results: PublishResult[] = [];

  for (const agent of opts.agents) {
    const dest = path.join(opts.repoRoot, "entries", opts.night, agent.id);
    let replaced = false;
    let earlierRunUrl: unknown = null;
    if (fs.existsSync(dest)) {
      if (!isReplaceable(dest)) throw new Error(`entries/${opts.night}/${agent.id} already exists.`);
      earlierRunUrl = readJson<{ run_url?: unknown }>(path.join(dest, "meta.json")).run_url ?? null;
      fs.rmSync(dest, { recursive: true, force: true });
      replaced = true;
    }

    const src = path.join(opts.artifactsDir, `entry-${agent.id}`);
    let problem: string | null = isPlainDir(src) ? null : "the run stopped before anything could be collected";
    if (!problem) problem = tidy(src, opts.maxEntryBytes, opts.maxLogBytes, imageExts);

    let meta: Record<string, unknown>;
    let secondScanHits = 0;
    if (!problem) {
      // Second scan, by key shape only (this job has no keys to compare against).
      const scan = redactDir(src, []);
      secondScanHits = scan.total;
      meta = readJson<Record<string, unknown>>(path.join(src, "meta.json"));
      // Facts that must not depend on what was uploaded.
      meta.agent = agent.id;
      meta.display_name = agent.display_name;
      if (opts.test) {
        meta.sample = true;
        meta.test_run = true;
      }
      if (secondScanHits > 0) {
        meta.secrets_redacted = Number(meta.secrets_redacted ?? 0) + secondScanHits;
        meta.second_scan_hits = secondScanHits;
      }
      for (const f of walk(src, { skipGenerated: false }).files) {
        if (f.rel === "meta.json") continue;
        copyPlainFile(f.abs, path.join(dest, ...f.rel.split("/")));
      }
    } else {
      // Still publish a record, so a missing night is never silent.
      meta = {
        ...(opts.test ? { sample: true, test_run: true } : {}),
        agent: agent.id,
        display_name: agent.display_name,
        model_id: null,
        cli: agent.cli,
        cli_version: agent.cli_version,
        prompt_version: opts.promptVersion,
        time_limit_minutes: opts.timeLimitMinutes,
        status: "harness_error",
        exit_code: null,
        secrets_redacted: 0,
        harness_note: `Nothing from this run could be published: ${problem}.`,
        ...(opts.runUrl ? { run_url: opts.runUrl } : {}),
      };
    }
    if (replaced) {
      // Kept on record: this is a second attempt at the night.
      meta.replaced_earlier_run = typeof earlierRunUrl === "string" ? earlierRunUrl : true;
    }
    writeJson(path.join(dest, "meta.json"), meta);
    results.push({ agent, meta, secondScanHits, problem, replaced });
  }
  return results;
}

/** Says where a cost came from, or why there isn't one. */
function costNote(meta: Record<string, unknown>): string {
  if (meta.cost_source === "estimated") return " (estimated)";
  if (meta.cost_usd == null && Array.isArray(meta.unpriced_models) && meta.unpriced_models.length) return " (no price on file)";
  return "";
}

/** Pull request title and description. Only harness facts go here, never the
 *  AI's own words (so nothing an AI writes can ping people on GitHub). */
export function pullRequestText(night: string, results: PublishResult[], test: boolean, runUrl?: string) {
  const when = formatDate(night, { weekday: true });
  const title = `${test ? "[Test run, do not merge] " : ""}Night of ${formatDate(night)}`;
  const rows = results.map(({ agent, meta }) => {
    const limit = typeof meta.time_limit_minutes === "number" ? ` of ${meta.time_limit_minutes} min` : "";
    const secrets = Number(meta.secrets_redacted ?? 0);
    return `| ${agent.display_name} | ${statusLabel(meta.status as string)} | ${
      meta.wrote_entry ? "Yes" : "No"
    } | ${formatDuration(meta.duration_seconds as number | undefined)}${limit} | ${formatCost(
      meta.cost_usd as number | null | undefined,
    )}${costNote(meta)} | ${secrets ? `⚠️ ${secrets} found and replaced` : "Nothing found"} |`;
  });

  const anySecrets = results.some(({ meta }) => Number(meta.secrets_redacted ?? 0) > 0);
  const lines = [
    test
      ? "> **This is a test run with a stand-in AI, not a real night. Close it without merging.**\n"
      : "",
    `## Night of ${when}`,
    "",
    "| AI | How it ended | Wrote an entry | Time used | Cost | Secret scan |",
    "|---|---|---|---|---|---|",
    ...rows,
    "",
  ];
  if (anySecrets) {
    lines.push(
      "> [!WARNING]",
      "> The secret scan found something that looked like a key and replaced it with `[REDACTED]`. Check the files listed in each `meta.json` (`secrets_redacted_files`) before merging. If an API key was involved, rotate it.",
      "",
    );
  }
  for (const { agent, problem } of results) {
    if (problem) lines.push(`- ${agent.display_name}: nothing could be published (${problem}).`);
  }
  for (const { agent, replaced } of results) {
    if (replaced) {
      lines.push(
        `- ${agent.display_name}: a second attempt at this night. It replaces the earlier record of a run that never got to work.`,
      );
    }
  }
  if (results.some((r) => r.problem || r.replaced)) lines.push("");
  lines.push(
    "### Before merging",
    "",
    "- [ ] Read each `ENTRY.md` in the **Files changed** tab.",
    "- [ ] Look at any pictures in `images/`.",
    "- [ ] Open the Vercel preview and check the night looks right.",
    "- [ ] Nothing in it should be harmful, private, or embarrassing to publish.",
    "",
    "Merging publishes this night on the website. Closing it without merging keeps it off the site (the pull request itself stays visible on GitHub).",
  );
  if (runUrl) lines.push("", `Run record: ${runUrl}`);
  return { title, body: lines.join("\n") + "\n" };
}
