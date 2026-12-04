// Writes meta.json: the facts about a run, recorded by the harness (never by
// the AI). The model, tool version, tokens and cost come from the session
// log that Claude Code prints, not from anything the AI says about itself.

import type { CollectReport } from "./collect.ts";
import type { Skipped } from "./files.ts";

export type Pricing = {
  input: number;
  output: number;
  cache_read: number;
  cache_write_5m: number;
  cache_write_1h: number;
};

export type AgentConfig = {
  id: string;
  display_name: string;
  cli: string;
  cli_package?: string;
  cli_version: string | null;
  model_id: string | null;
  secret_name?: string;
  pricing_usd_per_million_tokens?: Record<string, Pricing>;
};

type Tokens = { input: number; output: number; cacheRead: number; cacheWrite: number; cacheWrite5m: number; cacheWrite1h: number };

export type LogSummary = {
  cliVersion: string | null;
  /** The model that answered the main conversation most often. */
  modelId: string | null;
  modelsUsed: string[];
  assistantMessages: number;
  result: {
    subtype: string | null;
    costUsd: number | null;
    turns: number | null;
    webSearches: number;
    tokens: Tokens | null;
  } | null;
  /** Token totals from individual messages (used when there's no final result). */
  messageTokens: Record<string, Tokens>;
};

const num = (v: unknown): number => (typeof v === "number" && Number.isFinite(v) ? v : 0);
const zero = (): Tokens => ({ input: 0, output: 0, cacheRead: 0, cacheWrite: 0, cacheWrite5m: 0, cacheWrite1h: 0 });

/** Reads Claude Code's stream-json log (one JSON object per line). */
export function summarizeClaudeLog(text: string): LogSummary {
  let cliVersion: string | null = null;
  let initModel: string | null = null;
  let result: LogSummary["result"] = null;
  const usageById = new Map<string, { model: string; usage: Record<string, unknown> }>();
  const mainModels = new Map<string, number>();
  let assistantMessages = 0;

  for (const line of text.split("\n")) {
    if (!line.trim().startsWith("{")) continue;
    let o: Record<string, unknown>;
    try {
      o = JSON.parse(line);
    } catch {
      continue;
    }
    if (o.type === "system" && o.subtype === "init") {
      if (typeof o.claude_code_version === "string") cliVersion = o.claude_code_version;
      if (typeof o.model === "string") initModel = o.model;
    } else if (o.type === "assistant" && o.message && typeof o.message === "object") {
      const m = o.message as Record<string, unknown>;
      const model = typeof m.model === "string" ? m.model : null;
      if (!model || model === "<synthetic>") continue;
      assistantMessages++;
      if (o.parent_tool_use_id == null) mainModels.set(model, (mainModels.get(model) ?? 0) + 1);
      // One API response can arrive as several lines with the same id; keep the last.
      if (typeof m.id === "string" && m.usage && typeof m.usage === "object") {
        usageById.set(m.id, { model, usage: m.usage as Record<string, unknown> });
      }
    } else if (o.type === "result") {
      const tokens = zero();
      let webSearches = 0;
      let hasUsage = false;
      if (o.modelUsage && typeof o.modelUsage === "object") {
        for (const u of Object.values(o.modelUsage as Record<string, Record<string, unknown>>)) {
          hasUsage = true;
          tokens.input += num(u.inputTokens);
          tokens.output += num(u.outputTokens);
          tokens.cacheRead += num(u.cacheReadInputTokens);
          tokens.cacheWrite += num(u.cacheCreationInputTokens);
          webSearches += num(u.webSearchRequests);
        }
      }
      result = {
        subtype: typeof o.subtype === "string" ? o.subtype : null,
        costUsd: typeof o.total_cost_usd === "number" ? o.total_cost_usd : null,
        turns: typeof o.num_turns === "number" ? o.num_turns : null,
        webSearches,
        tokens: hasUsage ? tokens : null,
      };
    }
  }

  const messageTokens: Record<string, Tokens> = {};
  for (const { model, usage } of usageById.values()) {
    const t = (messageTokens[model] ??= zero());
    t.input += num(usage.input_tokens);
    t.output += num(usage.output_tokens);
    t.cacheRead += num(usage.cache_read_input_tokens);
    t.cacheWrite += num(usage.cache_creation_input_tokens);
    const cc = usage.cache_creation as Record<string, unknown> | undefined;
    if (cc && typeof cc === "object") {
      t.cacheWrite5m += num(cc.ephemeral_5m_input_tokens);
      t.cacheWrite1h += num(cc.ephemeral_1h_input_tokens);
    }
  }

  const modelId = [...mainModels.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] ?? initModel;
  const modelsUsed = [...new Set([...mainModels.keys(), ...Object.keys(messageTokens)])].sort();
  return { cliVersion, modelId, modelsUsed, assistantMessages, result, messageTokens };
}

/** Cost from token counts and list prices, or null if a model's price is unknown. */
export function estimateCost(messageTokens: Record<string, Tokens>, prices: Record<string, Pricing> = {}): number | null {
  let total = 0;
  const models = Object.keys(messageTokens);
  if (models.length === 0) return null;
  for (const model of models) {
    const p = prices[model];
    if (!p) return null;
    const t = messageTokens[model];
    const unlabeledWrites = Math.max(0, t.cacheWrite - t.cacheWrite5m - t.cacheWrite1h);
    total +=
      t.input * p.input +
      t.output * p.output +
      t.cacheRead * p.cache_read +
      (t.cacheWrite5m + unlabeledWrites) * p.cache_write_5m +
      t.cacheWrite1h * p.cache_write_1h;
  }
  return Math.round((total / 1_000_000) * 10_000) / 10_000;
}

export type Status = "completed" | "timed_out" | "failed" | "budget_cap" | "harness_error";

export function decideStatus(opts: {
  exitCode: number | null;
  durationSeconds: number;
  timeLimitMinutes: number;
  summary: LogSummary;
}): Status {
  const { exitCode, durationSeconds, timeLimitMinutes, summary } = opts;
  // 125-127: the container or command couldn't start at all.
  if (exitCode === null || exitCode === 125 || exitCode === 126 || exitCode === 127) return "harness_error";
  if (exitCode === 124) return "timed_out";
  if (exitCode === 137 && durationSeconds >= timeLimitMinutes * 60) return "timed_out";
  if (summary.result?.subtype === "error_max_budget_usd") return "budget_cap";
  if (exitCode === 0) return "completed";
  // It never got a single reply from the model (for example, the key was
  // rejected or the account had no credit): not the AI's doing.
  if (summary.assistantMessages === 0) return "harness_error";
  return "failed";
}

const HARNESS_NOTES: Partial<Record<Status, string>> = {
  harness_error:
    "The AI never got to work: the run stopped before the model replied (for example, the container failed to start, the API key was rejected, or the account was out of credit).",
};

export function buildMeta(input: {
  agent: AgentConfig;
  promptVersion: number;
  timeLimitMinutes: number;
  startedAt: string;
  endedAt: string;
  exitCode: number | null;
  runUrl?: string;
  test: boolean;
  summary: LogSummary;
  collect: CollectReport;
  logTruncated: boolean;
  secretsRedacted: number;
  redactedFiles: string[];
  stderrTail: string;
}): Record<string, unknown> {
  const { agent, summary } = input;
  const duration = Math.max(0, Math.round((Date.parse(input.endedAt) - Date.parse(input.startedAt)) / 1000));
  const status = decideStatus({
    exitCode: input.exitCode,
    durationSeconds: duration,
    timeLimitMinutes: input.timeLimitMinutes,
    summary,
  });

  // Cost and tokens: prefer Claude Code's own end-of-run totals (they include
  // helper calls and sub-agents). If the run was cut off before it printed
  // them, add up the individual replies instead and say so.
  let costUsd: number | null = summary.result?.costUsd ?? null;
  let costSource: "cli" | "estimated" | null = costUsd != null ? "cli" : null;
  let tokens = summary.result?.tokens ?? null;
  if (costUsd == null) {
    costUsd = estimateCost(summary.messageTokens, agent.pricing_usd_per_million_tokens);
    if (costUsd != null) costSource = "estimated";
  }
  if (!tokens && Object.keys(summary.messageTokens).length > 0) {
    tokens = Object.values(summary.messageTokens).reduce((a, t) => ({
      input: a.input + t.input,
      output: a.output + t.output,
      cacheRead: a.cacheRead + t.cacheRead,
      cacheWrite: a.cacheWrite + t.cacheWrite,
      cacheWrite5m: 0,
      cacheWrite1h: 0,
    }));
  }
  const usage: Record<string, number> = {};
  if (tokens) {
    usage.input_tokens = tokens.input;
    usage.output_tokens = tokens.output;
    usage.cache_read_tokens = tokens.cacheRead;
    usage.cache_write_tokens = tokens.cacheWrite;
  }
  if (summary.result?.webSearches) usage.web_searches = summary.result.webSearches;

  const skipped: Skipped[] = input.collect.skipped;
  const meta: Record<string, unknown> = {
    ...(input.test ? { sample: true, test_run: true } : {}),
    agent: agent.id,
    display_name: agent.display_name,
    model_id: summary.modelId,
    models_used: summary.modelsUsed,
    cli: agent.cli,
    cli_version: summary.cliVersion ?? agent.cli_version,
    prompt_version: input.promptVersion,
    time_limit_minutes: input.timeLimitMinutes,
    started_at: input.startedAt,
    ended_at: input.endedAt,
    duration_seconds: duration,
    status,
    exit_code: input.exitCode,
    stop_reason: summary.result?.subtype ?? null,
    turns: summary.result?.turns ?? null,
    usage,
    cost_usd: costUsd,
    cost_source: costSource,
    secrets_redacted: input.secretsRedacted,
    ...(input.redactedFiles.length ? { secrets_redacted_files: input.redactedFiles } : {}),
    wrote_entry: input.collect.wroteEntry,
    files_kept: input.collect.files,
    images_kept: input.collect.images,
    skipped_count: input.collect.skippedCount,
    ...(skipped.length ? { skipped } : {}),
    ...(input.logTruncated ? { log_truncated: true } : {}),
    ...(input.stderrTail ? { stderr_tail: input.stderrTail } : {}),
    ...(HARNESS_NOTES[status] ? { harness_note: HARNESS_NOTES[status] } : {}),
    ...(input.runUrl ? { run_url: input.runUrl } : {}),
  };
  return meta;
}
