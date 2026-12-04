// Turns a raw session log (one JSON object per line) into readable events
// for the "Behind the scenes" log viewer. Every line keeps its raw text, so
// the viewer can always show exactly what the tool recorded.
//
// Each company's tool writes a different format: Claude Code's and Gemini
// CLI's "stream-json", and Codex CLI's "exec --json". The shapes follow each
// tool's source code at the version the harness pins. Anything unrecognized
// still shows up, as "other", with its raw JSON.

export type LogEvent =
  | { kind: "start"; text: string }
  | { kind: "prompt"; text: string }
  | { kind: "say"; text: string }
  | { kind: "think"; text: string }
  | { kind: "tool"; name: string; summary: string; detail: string }
  | { kind: "tool_result"; text: string; isError: boolean }
  | { kind: "error"; text: string }
  | { kind: "end"; text: string }
  | { kind: "other"; text: string };

/** One shown line. `last` is set when several raw lines were joined into one (n to last). */
export type LogLine = { n: number; last?: number; raw: string; events: LogEvent[] };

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

// ---- Codex CLI (exec --json) ----
function codex(o: Json): LogEvent[] | null {
  const t = str(o.type) ?? "";
  if (t === "thread.started") return [{ kind: "start", text: "Session started" }];
  if (t === "turn.completed") return [{ kind: "end", text: "Session finished" }];
  if (t === "turn.failed" || t === "error") {
    const err = isObj(o.error) ? str(o.error.message) : str(o.message);
    return [{ kind: "error", text: err ?? "Error" }];
  }
  if (t.startsWith("item.") && isObj(o.item)) {
    const it = o.item;
    // "started" and "updated" repeat what "completed" says, so only the
    // completed item is shown. The exception is a plan (todo_list): its
    // "completed" comes only when the session ends on its own, so the first
    // version is shown too, in case the time limit stops the session.
    if (t !== "item.completed" && !(t === "item.started" && it.type === "todo_list")) return [];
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
      case "mcp_tool_call": {
        const name = [str(it.server), str(it.tool)].filter(Boolean).join(" / ") || "tool";
        const out: LogEvent[] = [{ kind: "tool", name, summary: toolSummary(it.arguments), detail: pretty(it.arguments) }];
        const err = isObj(it.error) ? str(it.error.message) : null;
        if (err) out.push({ kind: "tool_result", text: err, isError: true });
        else if (it.result != null) {
          const text = isObj(it.result) && "content" in it.result ? contentText(it.result.content) : pretty(it.result);
          out.push({ kind: "tool_result", text, isError: false });
        }
        return out;
      }
      case "collab_tool_call":
        // Codex handing work to (or checking on) helper agents of its own.
        return [
          {
            kind: "tool",
            name: `helper agents${str(it.tool) ? ` (${it.tool})` : ""}`,
            summary: oneLine(str(it.prompt) ?? ""),
            detail: pretty(it),
          },
        ];
      case "todo_list": {
        const items = Array.isArray(it.items) ? it.items.filter(isObj) : [];
        const done = items.filter((x) => x.completed === true).length;
        return [
          {
            kind: "tool",
            name: "plan",
            summary: `${done} of ${items.length} steps done`,
            detail: items.map((x) => `${x.completed === true ? "[x]" : "[ ]"} ${str(x.text) ?? ""}`).join("\n"),
          },
        ];
      }
      case "error":
        return [{ kind: "error", text: str(it.message) ?? "Error" }];
      default:
        return [{ kind: "other", text: `Codex step: ${str(it.type) ?? "unknown"}` }];
    }
  }
  if (t === "turn.started") return [];
  return null;
}

// ---- Gemini CLI (--output-format stream-json) ----
// Replies arrive in small pieces ("delta": true); parseLog joins them.
function gemini(o: Json): LogEvent[] | null {
  switch (o.type) {
    case "init":
      return [{ kind: "start", text: `Session started${str(o.model) ? ` (model: ${o.model})` : ""}` }];
    case "message":
      if (o.role === "assistant") return [{ kind: "say", text: contentText(o.content) }];
      // Gemini CLI repeats the prompt it was given at the top of its log.
      if (o.role === "user") return [{ kind: "prompt", text: contentText(o.content) }];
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

function parseOne(raw: string): { events: LogEvent[]; piece: boolean } {
  let o: unknown;
  try {
    o = JSON.parse(raw);
  } catch {
    return { events: [{ kind: "other", text: "A line that isn't valid JSON (shown raw)" }], piece: false };
  }
  if (!isObj(o)) return { events: [{ kind: "other", text: "Unrecognized log line" }], piece: false };
  const events = claude(o) ?? codex(o) ?? gemini(o) ?? [{ kind: "other", text: `Event: ${str(o.type) ?? "unknown"}` }];
  // A piece of a reply that Gemini CLI streams a few words at a time.
  const piece = o.type === "message" && o.role === "assistant" && o.delta === true;
  return { events, piece };
}

export function parseLogLine(raw: string): LogEvent[] {
  return parseOne(raw).events;
}

/**
 * The first `maxLines` lines of a log, ready to show. Consecutive pieces of
 * one streamed reply are joined into a single message (and a single raw view).
 * Lines with nothing to show on their own (such as "a step started") are kept
 * in the raw view of the line after them. `total` counts raw lines.
 */
export function parseLog(text: string, maxLines = 3000): { lines: LogLine[]; total: number } {
  const all = text.replace(/\r\n?/g, "\n").split("\n").filter((l) => l.trim() !== "");
  const shown = all.slice(0, maxLines);
  const lines: LogLine[] = [];
  let reply: { line: LogLine; say: { kind: "say"; text: string } } | null = null;
  let held: { n: number; raw: string } | null = null; // silent lines waiting for the next line
  for (const [i, raw] of shown.entries()) {
    const { events, piece } = parseOne(raw);
    if (events.length === 0 && i < shown.length - 1) {
      held = held ? { n: held.n, raw: held.raw + "\n" + raw } : { n: i + 1, raw };
      continue;
    }
    const first = events[0];
    const say = piece && events.length === 1 && first?.kind === "say" ? first : null;
    if (say && reply && !held) {
      reply.say.text += say.text;
      reply.line.raw += "\n" + raw;
      reply.line.last = i + 1;
      continue;
    }
    const line: LogLine = held
      ? { n: held.n, last: i + 1, raw: held.raw + "\n" + raw, events }
      : { n: i + 1, raw, events };
    held = null;
    lines.push(line);
    reply = say ? { line, say } : null;
  }
  return { lines, total: all.length };
}
