// Writes meta.json: the facts about a run, recorded by the harness (never by
// the AI). The model, tool version, tokens and cost come from the session
// log each tool prints (and, for Codex, its own session record), not from
// anything the AI says about itself.

import type { CollectReport } from "./collect.ts";
import type { Skipped } from "./files.ts";
import type { GivenBack } from "./prepare.ts";

/** List prices in US dollars per million tokens. */
export type Pricing = {
  input: number;
  output: number;
  cache_read: number;
  /** Writing to the prompt cache (OpenAI). */
  cache_write?: number;
  /** Writing to the prompt cache for 5 minutes / 1 hour (Anthropic). */
  cache_write_5m?: number;
  cache_write_1h?: number;
  /** YYYY-MM-DD: this price applies to runs on or after this date. */
  from?: string;
};

export type AgentConfig = {
  id: string;
  display_name: string;
  cli: string;
  cli_package?: string;
  cli_version: string | null;
  cli_bin?: string;
  model_id: string | null;
  /** Name of the GitHub secret holding the key. */
  secret_name?: string;
  /** Start of the made-up key used in free test runs, shaped like this company's real keys. */
  test_key_prefix?: string;
  /** Name of the environment variable the CLI reads its key from. */
  key_env?: string;
  /** A folder in the box's home copied out after the run (Codex's session record). */
  export_home_dir?: string;
  /** A price, or a list of prices that change on given dates. */
  pricing_usd_per_million_tokens?: Record<string, Pricing | Pricing[]>;
};

/**
 * Token counts in one shape for every tool. `input` is input that was NOT
 * read from or written to the prompt cache; those are counted separately,
 * because they're priced differently.
 */
export type Tokens = {
  input: number;
  output: number;
  cacheRead: number;
  cacheWrite: number;
  cacheWrite5m: number;
  cacheWrite1h: number;
};

export type LogSummary = {
  cliVersion: string | null;
  /** The model that answered the main conversation most often. */
  modelId: string | null;
  modelsUsed: string[];
  /** Replies, tool calls and other signs that the model actually worked. */
  assistantMessages: number;
  result: {
    subtype: string | null;
    costUsd: number | null;
    turns: number | null;
    webSearches: number;
    tokens: Tokens | null;
  } | null;
  /** Token totals per model, used to estimate the cost when the tool doesn't report one. */
  messageTokens: Record<string, Tokens>;
};

const num = (v: unknown): number => (typeof v === "number" && Number.isFinite(v) ? v : 0);
const zero = (): Tokens => ({ input: 0, output: 0, cacheRead: 0, cacheWrite: 0, cacheWrite5m: 0, cacheWrite1h: 0 });
const isObj = (v: unknown): v is Record<string, unknown> => typeof v === "object" && v !== null && !Array.isArray(v);
const addTokens = (a: Tokens, b: Tokens): Tokens => ({
  input: a.input + b.input,
  output: a.output + b.output,
  cacheRead: a.cacheRead + b.cacheRead,
  cacheWrite: a.cacheWrite + b.cacheWrite,
  cacheWrite5m: a.cacheWrite5m + b.cacheWrite5m,
  cacheWrite1h: a.cacheWrite1h + b.cacheWrite1h,
});
const hasTokens = (t: Tokens) => t.input + t.output + t.cacheRead + t.cacheWrite > 0;

function* jsonLines(text: string): Generator<Record<string, unknown>> {
  for (const line of text.split("\n")) {
    if (!line.trim().startsWith("{")) continue;
    try {
      const o = JSON.parse(line);
      if (isObj(o)) yield o;
    } catch {
      // not a JSON line; skip it
    }
  }
}

/** The most frequent value, or null. */
function mostCommon(counts: Map<string, number>): string | null {
  return [...counts.entries()].sort((a, b) => b[1] - a[1])[0]?.[0] ?? null;
}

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

/** Codex's token counts, where input includes the cached part. */
function codexTokens(u: Record<string, unknown>): Tokens {
  const cached = num(u.cached_input_tokens);
  const written = num(u.cache_write_input_tokens);
  return {
    ...zero(),
    input: Math.max(0, num(u.input_tokens) - cached - written),
    cacheRead: cached,
    cacheWrite: written,
    output: num(u.output_tokens),
  };
}

/**
 * Reads Codex's `codex exec --json` log, plus its own session record files
 * (rollouts). The log only reports tokens at the very end, so a run stopped by
 * the time limit has none there; the session record keeps running totals and
 * also says which model each turn used, and the CLI version.
 */
export function summarizeCodexLog(text: string, rollouts: string[] = [], requestedModel: string | null = null): LogSummary {
  let assistantMessages = 0;
  let webSearches = 0;
  let finalUsage: Record<string, unknown> | null = null;
  let result: LogSummary["result"] = null;

  for (const o of jsonLines(text)) {
    const t = typeof o.type === "string" ? o.type : "";
    if (t === "item.completed" && isObj(o.item)) {
      assistantMessages++;
      if (o.item.type === "web_search") webSearches++;
    } else if (t === "turn.completed") {
      if (isObj(o.usage)) finalUsage = o.usage;
      result = { subtype: "success", costUsd: null, turns: null, webSearches: 0, tokens: null };
    } else if (t === "turn.failed") {
      result = { subtype: "error", costUsd: null, turns: null, webSearches: 0, tokens: null };
    }
  }

  // The session record: find the model for each turn, the CLI version, and the
  // largest running token total. Searched loosely, so small format changes in
  // a new Codex version don't break it.
  const models = new Map<string, number>();
  let cliVersion: string | null = null;
  let bestTotal: Record<string, unknown> | null = null;
  const consider = (u: unknown) => {
    if (!isObj(u)) return;
    const total = num(u.total_tokens) || num(u.input_tokens) + num(u.output_tokens);
    const best = bestTotal ? num(bestTotal.total_tokens) || num(bestTotal.input_tokens) + num(bestTotal.output_tokens) : -1;
    if (total > best) bestTotal = u;
  };
  const visit = (v: unknown, depth: number) => {
    if (depth > 8 || !isObj(v)) return;
    if (typeof v.cli_version === "string" && !cliVersion) cliVersion = v.cli_version;
    if (typeof v.model === "string" && ("approval_policy" in v || "cwd" in v)) {
      models.set(v.model, (models.get(v.model) ?? 0) + 1);
    }
    if ("total_token_usage" in v) consider(v.total_token_usage);
    if ("thread_token_usage" in v) consider(v.thread_token_usage);
    for (const child of Object.values(v)) visit(child, depth + 1);
  };
  for (const r of rollouts) for (const o of jsonLines(r)) visit(o, 0);

  const usage = finalUsage ?? bestTotal;
  const modelId = mostCommon(models);
  const tokens = usage ? codexTokens(usage) : null;
  // Price the tokens by the model the session record names; if it's missing,
  // by the model the harness asked for (still only an estimate).
  const priceModel = modelId ?? requestedModel;
  const messageTokens: Record<string, Tokens> = tokens && priceModel && hasTokens(tokens) ? { [priceModel]: tokens } : {};
  if (result) result = { ...result, webSearches, tokens };

  return {
    cliVersion,
    modelId,
    modelsUsed: [...models.keys()].sort(),
    assistantMessages,
    result,
    messageTokens,
  };
}

/**
 * Reads Gemini CLI's `--output-format stream-json` log. Its final "result"
 * line has token counts per model; Gemini CLI writes one even when it's
 * interrupted or hits an error.
 */
export function summarizeGeminiLog(text: string): LogSummary {
  let initModel: string | null = null;
  let assistantMessages = 0;
  let webSearches = 0;
  let result: LogSummary["result"] = null;
  const messageTokens: Record<string, Tokens> = {};

  for (const o of jsonLines(text)) {
    if (o.type === "init" && typeof o.model === "string") initModel = o.model;
    else if (o.type === "message" && o.role === "assistant") assistantMessages++;
    else if (o.type === "tool_use") {
      assistantMessages++;
      if (typeof o.tool_name === "string" && /web_search|google_search/i.test(o.tool_name)) webSearches++;
    } else if (o.type === "result") {
      const err = isObj(o.error) && typeof o.error.type === "string" ? o.error.type : null;
      let tokens: Tokens | null = null;
      const stats = isObj(o.stats) ? o.stats : null;
      if (stats && isObj(stats.models)) {
        for (const k of Object.keys(messageTokens)) delete messageTokens[k];
        for (const [model, m] of Object.entries(stats.models)) {
          if (!isObj(m)) continue;
          const prompt = num(m.input_tokens);
          const cached = num(m.cached);
          // Output is billed including the model's thinking, which Gemini CLI
          // counts in the total but not in output_tokens.
          const t: Tokens = {
            ...zero(),
            input: typeof m.input === "number" ? num(m.input) : Math.max(0, prompt - cached),
            cacheRead: cached,
            output: Math.max(num(m.output_tokens), num(m.total_tokens) - prompt),
          };
          messageTokens[model] = t;
          tokens = tokens ? addTokens(tokens, t) : t;
        }
      }
      result = {
        subtype: o.status === "success" ? "success" : (err ?? "error"),
        costUsd: null,
        turns: null,
        webSearches,
        tokens,
      };
    }
  }

  const byUse = new Map(Object.entries(messageTokens).map(([m, t]) => [m, t.input + t.output + t.cacheRead]));
  const modelId = mostCommon(byUse) ?? initModel;
  const modelsUsed = [...new Set([...Object.keys(messageTokens), ...(initModel ? [initModel] : [])])].sort();
  return { cliVersion: null, modelId, modelsUsed, assistantMessages, result, messageTokens };
}

/** Reads the log in the format of the given agent's CLI. */
export function summarizeLog(
  agent: AgentConfig,
  text: string,
  extras: { rollouts?: string[] } = {},
): LogSummary {
  if (agent.id === "codex") return summarizeCodexLog(text, extras.rollouts ?? [], agent.model_id);
  if (agent.id === "gemini") return summarizeGeminiLog(text);
  return summarizeClaudeLog(text);
}

/** The price in effect on a date (YYYY-MM-DD) for a model, if known. */
export function priceFor(
  prices: AgentConfig["pricing_usd_per_million_tokens"],
  model: string,
  date: string,
): Pricing | null {
  const p = prices?.[model];
  if (!p) return null;
  const list = (Array.isArray(p) ? p : [p]).filter((x) => !x.from || x.from <= date);
  list.sort((a, b) => (a.from ?? "").localeCompare(b.from ?? ""));
  return list.at(-1) ?? null;
}

/** Models that used tokens but have no known price. */
export function unpricedModels(
  messageTokens: Record<string, Tokens>,
  prices: AgentConfig["pricing_usd_per_million_tokens"] = {},
  date = new Date().toISOString().slice(0, 10),
): string[] {
  return Object.keys(messageTokens).filter((m) => hasTokens(messageTokens[m]) && !priceFor(prices, m, date));
}

/** Cost from token counts and list prices, or null if a model's price is unknown. */
export function estimateCost(
  messageTokens: Record<string, Tokens>,
  prices: AgentConfig["pricing_usd_per_million_tokens"] = {},
  date = new Date().toISOString().slice(0, 10),
): number | null {
  let total = 0;
  const models = Object.keys(messageTokens).filter((m) => hasTokens(messageTokens[m]));
  if (models.length === 0) return null;
  for (const model of models) {
    const p = priceFor(prices, model, date);
    if (!p) return null;
    const t = messageTokens[model];
    const unlabeledWrites = Math.max(0, t.cacheWrite - t.cacheWrite5m - t.cacheWrite1h);
    const writePrice = p.cache_write_5m ?? p.cache_write ?? p.input;
    total +=
      t.input * p.input +
      t.output * p.output +
      t.cacheRead * p.cache_read +
      (t.cacheWrite5m + unlabeledWrites) * writePrice +
      t.cacheWrite1h * (p.cache_write_1h ?? writePrice);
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
    "The AI never got to work: the run stopped before the model replied (for example, the container failed to start, the API key was missing or rejected, or the account was out of credit).",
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
  /** Files the harness had lost and put back before this run (harness/give-back.json). */
  givenBack?: GivenBack[];
  logTruncated: boolean;
  secretsRedacted: number;
  redactedFiles: string[];
  stderrTail: string;
  /** What the installed CLI reported for `--version` when the box was built. */
  installedCliVersion?: string | null;
}): Record<string, unknown> {
  const { agent, summary } = input;
  const runDate = input.startedAt.slice(0, 10);
  const duration = Math.max(0, Math.round((Date.parse(input.endedAt) - Date.parse(input.startedAt)) / 1000));
  const status = decideStatus({
    exitCode: input.exitCode,
    durationSeconds: duration,
    timeLimitMinutes: input.timeLimitMinutes,
    summary,
  });

  // Cost and tokens: prefer the tool's own end-of-run cost (only Claude Code
  // reports one; it includes helper calls and sub-agents). Otherwise estimate
  // it from the token counts at list prices, and say so.
  let costUsd: number | null = summary.result?.costUsd ?? null;
  let costSource: "cli" | "estimated" | null = costUsd != null ? "cli" : null;
  let tokens = summary.result?.tokens ?? null;
  const unpriced: string[] = [];
  if (costUsd == null) {
    costUsd = estimateCost(summary.messageTokens, agent.pricing_usd_per_million_tokens, runDate);
    if (costUsd != null) costSource = "estimated";
    else unpriced.push(...unpricedModels(summary.messageTokens, agent.pricing_usd_per_million_tokens, runDate));
  }
  if (!tokens && Object.keys(summary.messageTokens).length > 0) {
    tokens = Object.values(summary.messageTokens).reduce(addTokens);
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
    cli_version: summary.cliVersion ?? input.installedCliVersion ?? agent.cli_version,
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
    ...(unpriced.length ? { unpriced_models: unpriced } : {}),
    secrets_redacted: input.secretsRedacted,
    ...(input.redactedFiles.length ? { secrets_redacted_files: input.redactedFiles } : {}),
    wrote_entry: input.collect.wroteEntry,
    files_kept: input.collect.files,
    images_kept: input.collect.images,
    skipped_count: input.collect.skippedCount,
    ...(skipped.length ? { skipped } : {}),
    ...(input.givenBack?.length ? { given_back: input.givenBack } : {}),
    ...(input.logTruncated ? { log_truncated: true } : {}),
    ...(input.stderrTail ? { stderr_tail: input.stderrTail } : {}),
    ...(HARNESS_NOTES[status] ? { harness_note: HARNESS_NOTES[status] } : {}),
    ...(input.runUrl ? { run_url: input.runUrl } : {}),
  };
  return meta;
}
