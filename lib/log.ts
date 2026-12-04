// Turns a raw session log (one JSON object per line) into readable events
// for the "Behind the scenes" log viewer. Every line keeps its raw text, so
// the viewer can always show exactly what the tool recorded.
//
// Each company's tool writes a different format. The Claude Code shapes are
// well known; the Codex and Gemini shapes are best guesses until Phase 3,
// when real logs arrive. Anything unrecognized still shows up, as "other",
// with its raw JSON.

export type LogEvent =
  | { kind: "start"; text: string }
  | { kind: "say"; text: string }
  | { kind: "think"; text: string }
  | { kind: "tool"; name: string; summary: string; detail: string }
  | { kind: "tool_result"; text: string; isError: boolean }
  | { kind: "error"; text: string }
  | { kind: "end"; text: string }
  | { kind: "other"; text: string };

export type LogLine = { n: number; raw: string; events: LogEvent[] };

type Json = Record<string, unknown>;

const isObj = (v: unknown): v is Json => typeof v === "object" && v !== null && !Array.isArray(v);
const str = (v: unknown): string | null => (typeof v === "string" ? v : null);

function oneLine(s: string, max = 120): string {
  const flat = s.replace(/\s+/g, " ").trim();
  return flat.length > max ? flat.slice(0, max - 1) + "…" : flat;
}

function pretty(v: unknown): string {
  if (typeof v === "string") return v;
  try {
    return JSON.stringify(v, null, 2);
  } catch {
    return String(v);
  }
}

/** A short description of what a tool call was about. */
function toolSummary(input: unknown): string {
  if (!isObj(input)) return typeof input === "string" ? oneLine(input) : "";
  for (const k of ["command", "file_path", "path", "pattern", "url", "query", "description", "prompt"]) {
    const v = str(input[k]);
    if (v) return oneLine(v);
  }
  return "";
}

/** Text out of a tool result's content, which may be a string or a list of blocks. */
function contentText(c: unknown): string {
  if (typeof c === "string") return c;
  if (Array.isArray(c)) {
    return c
      .map((b) => (isObj(b) ? (str(b.text) ?? (b.type === "image" ? "[image]" : pretty(b))) : String(b)))
      .join("\n");
  }
  return c == null ? "" : pretty(c);
}

// ---- Claude Code (--output-format stream-json) ----
function claude(o: Json): LogEvent[] | null {
  const msg = isObj(o.message) ? o.message : null;
  if (o.type === "system" && o.subtype === "init") {
    return [{ kind: "start", text: `Session started${str(o.model) ? ` (model: ${o.model})` : ""}` }];
  }
  // Claude Code reports only an estimate of how much the model thought here,
  // not the thinking itself.
  if (o.type === "system" && o.subtype === "thinking_tokens") {
    const n = typeof o.estimated_tokens_delta === "number" ? o.estimated_tokens_delta : null;
    return [
      { kind: "other", text: `Thinking${n != null ? ` (about ${n} tokens)` : ""}. The tool doesn't record what was thought.` },
    ];
  }
  if (o.type === "assistant" && msg && Array.isArray(msg.content)) {
    const out: LogEvent[] = [];
    for (const b of msg.content) {
      if (!isObj(b)) continue;
      if (b.type === "text" && str(b.text)) out.push({ kind: "say", text: b.text as string });
      else if (b.type === "thinking" && str(b.thinking)) out.push({ kind: "think", text: b.thinking as string });
      else if (b.type === "tool_use")
        out.push({ kind: "tool", name: str(b.name) ?? "tool", summary: toolSummary(b.input), detail: pretty(b.input) });
    }
    return out;
  }
  if (o.type === "user" && msg && Array.isArray(msg.content)) {
    const out: LogEvent[] = [];
    for (const b of msg.content) {
      if (isObj(b) && b.type === "tool_result") {
        out.push({ kind: "tool_result", text: contentText(b.content), isError: b.is_error === true });
      }
    }
    return out.length ? out : null;
  }
  // Claude's final line always has a subtype; Gemini's "result" line doesn't.
  if (o.type === "result" && typeof o.subtype === "string") {
    const failed = o.is_error === true || (str(o.subtype) ?? "").startsWith("error");
    return [{ kind: "end", text: failed ? `Session ended with an error (${o.subtype ?? "unknown"})` : "Session finished" }];
  }
  return null;
}

// ---- Codex CLI (exec --json) — verify against real logs in Phase 3 ----
function codex(o: Json): LogEvent[] | null {
  const t = str(o.type) ?? "";
  if (t === "thread.started") return [{ kind: "start", text: "Session started" }];
  if (t === "turn.completed") return [{ kind: "end", text: "Session finished" }];
  if (t === "turn.failed" || t === "error") {
    const err = isObj(o.error) ? str(o.error.message) : str(o.message);
    return [{ kind: "error", text: err ?? "Error" }];
  }
  if (t.startsWith("item.") && isObj(o.item)) {
    if (t !== "item.completed") return []; // started/updated duplicates the completed item
    const it = o.item;
    switch (it.type) {
      case "agent_message":
        return [{ kind: "say", text: str(it.text) ?? "" }];
      case "reasoning":
        return [{ kind: "think", text: str(it.text) ?? "" }];
      case "command_execution": {
        const cmd = str(it.command) ?? "";
        const code = typeof it.exit_code === "number" ? it.exit_code : null;
        return [
          { kind: "tool", name: "shell", summary: oneLine(cmd), detail: cmd },
          { kind: "tool_result", text: str(it.aggregated_output) ?? "", isError: code !== null && code !== 0 },
        ];
      }
      case "file_change": {
        const paths = Array.isArray(it.changes)
          ? it.changes.map((c) => (isObj(c) ? `${c.kind ?? "change"} ${c.path ?? ""}` : "")).join(", ")
          : "";
        return [{ kind: "tool", name: "edit files", summary: oneLine(paths), detail: pretty(it.changes) }];
      }
      case "web_search":
        return [{ kind: "tool", name: "web search", summary: oneLine(str(it.query) ?? ""), detail: pretty(it) }];
      case "error":
        return [{ kind: "error", text: str(it.message) ?? "Error" }];
      default:
        return null;
    }
  }
  if (t === "turn.started") return [];
  return null;
}

// ---- Gemini CLI (--output-format stream-json) — verify in Phase 3 ----
function gemini(o: Json): LogEvent[] | null {
  switch (o.type) {
    case "init":
      return [{ kind: "start", text: `Session started${str(o.model) ? ` (model: ${o.model})` : ""}` }];
    case "message":
      if (o.role === "assistant") return [{ kind: "say", text: contentText(o.content) }];
      return [{ kind: "other", text: `Message from ${str(o.role) ?? "unknown"}` }];
    case "tool_use":
      return [
        {
          kind: "tool",
          name: str(o.tool_name) ?? "tool",
          summary: toolSummary(o.parameters),
          detail: pretty(o.parameters),
        },
      ];
    case "tool_result": {
      const err = isObj(o.error) ? str(o.error.message) : null;
      return [{ kind: "tool_result", text: str(o.output) ?? err ?? "", isError: o.status === "error" }];
    }
    case "error":
      return [{ kind: "error", text: str(o.message) ?? "Error" }];
    case "result": {
      const failed = o.status === "error";
      const err = isObj(o.error) ? str(o.error.message) : null;
      return [{ kind: "end", text: failed ? `Session ended with an error${err ? `: ${err}` : ""}` : "Session finished" }];
    }
    default:
      return null;
  }
}

export function parseLogLine(raw: string): LogEvent[] {
  let o: unknown;
  try {
    o = JSON.parse(raw);
  } catch {
    return [{ kind: "other", text: "A line that isn't valid JSON (shown raw)" }];
  }
  if (!isObj(o)) return [{ kind: "other", text: "Unrecognized log line" }];
  return claude(o) ?? codex(o) ?? gemini(o) ?? [{ kind: "other", text: `Event: ${str(o.type) ?? "unknown"}` }];
}

export function parseLog(text: string, maxLines = 3000): { lines: LogLine[]; total: number } {
  const all = text.replace(/\r\n?/g, "\n").split("\n").filter((l) => l.trim() !== "");
  const lines = all.slice(0, maxLines).map((raw, i) => ({ n: i + 1, raw, events: parseLogLine(raw) }));
  return { lines, total: all.length };
}
