import { test } from "node:test";
import assert from "node:assert/strict";
import { parseLog, parseLogLine } from "./log.ts";

test("Claude: text and tool call in one message become two events", () => {
  const ev = parseLogLine(
    JSON.stringify({
      type: "assistant",
      message: { content: [{ type: "text", text: "Hi" }, { type: "tool_use", name: "Bash", input: { command: "ls -la" } }] },
    }),
  );
  assert.deepEqual(ev.map((e) => e.kind), ["say", "tool"]);
  assert.equal(ev[1].kind === "tool" && ev[1].summary, "ls -la");
});

test("Claude: tool errors are flagged", () => {
  const [ev] = parseLogLine(
    JSON.stringify({ type: "user", message: { content: [{ type: "tool_result", content: "boom", is_error: true }] } }),
  );
  assert.deepEqual(ev, { kind: "tool_result", text: "boom", isError: true });
});

test("Claude: thinking estimates get a plain label", () => {
  const [ev] = parseLogLine(
    JSON.stringify({ type: "system", subtype: "thinking_tokens", estimated_tokens: 222, estimated_tokens_delta: 172 }),
  );
  assert.deepEqual(ev, { kind: "other", text: "Thinking (about 172 tokens). The tool doesn't record what was thought." });
});

test("Claude and Gemini 'result' lines are told apart", () => {
  const [c] = parseLogLine(JSON.stringify({ type: "result", subtype: "success", is_error: false }));
  assert.deepEqual(c, { kind: "end", text: "Session finished" });
  const [g] = parseLogLine(JSON.stringify({ type: "result", status: "error", error: { message: "gave up" } }));
  assert.deepEqual(g, { kind: "end", text: "Session ended with an error: gave up" });
});

test("Codex: a command becomes a tool call plus its output", () => {
  const ev = parseLogLine(
    JSON.stringify({
      type: "item.completed",
      item: { type: "command_execution", command: "node x.js", aggregated_output: "out", exit_code: 1 },
    }),
  );
  assert.deepEqual(ev.map((e) => e.kind), ["tool", "tool_result"]);
  assert.equal(ev[1].kind === "tool_result" && ev[1].isError, true);
});

test("Codex: plans, helper tools and unknown steps are shown", () => {
  const plan = { type: "todo_list", items: [{ text: "Sketch", completed: true }, { text: "Build", completed: false }] };
  const [started] = parseLogLine(JSON.stringify({ type: "item.started", item: plan }));
  assert.deepEqual(started, { kind: "tool", name: "plan", summary: "1 of 2 steps done", detail: "[x] Sketch\n[ ] Build" });
  // Other items show only once, when completed.
  assert.deepEqual(parseLogLine(JSON.stringify({ type: "item.started", item: { type: "agent_message", text: "x" } })), []);

  const mcp = parseLogLine(
    JSON.stringify({
      type: "item.completed",
      item: { type: "mcp_tool_call", server: "docs", tool: "search", arguments: { query: "svg" }, error: { message: "nope" } },
    }),
  );
  assert.deepEqual(mcp, [
    { kind: "tool", name: "docs / search", summary: "svg", detail: '{\n  "query": "svg"\n}' },
    { kind: "tool_result", text: "nope", isError: true },
  ]);

  const [odd] = parseLogLine(JSON.stringify({ type: "item.completed", item: { type: "brand_new_thing" } }));
  assert.deepEqual(odd, { kind: "other", text: "Codex step: brand_new_thing" });
});

test("Gemini: the prompt is labelled and streamed pieces become one message", () => {
  const piece = (content: string) => JSON.stringify({ type: "message", role: "assistant", content, delta: true });
  const text = [
    JSON.stringify({ type: "message", role: "user", content: "Tonight is yours." }),
    piece("I'll make "),
    piece("a small "),
    piece("garden."),
    JSON.stringify({ type: "tool_use", tool_name: "write_file", tool_id: "t1", parameters: { file_path: "a.txt" } }),
    piece("Done."),
  ].join("\n");
  const { lines, total } = parseLog(text);
  assert.equal(total, 6);
  assert.deepEqual(lines[0].events, [{ kind: "prompt", text: "Tonight is yours." }]);
  assert.deepEqual(lines[1].events, [{ kind: "say", text: "I'll make a small garden." }]);
  assert.equal(lines[1].n, 2);
  assert.equal(lines[1].last, 4);
  assert.equal(lines[1].raw.split("\n").length, 3);
  assert.equal(lines[2].events[0].kind, "tool");
  // A tool call ends the reply; the next piece starts a new message.
  assert.deepEqual(lines[3].events, [{ kind: "say", text: "Done." }]);
  assert.equal(lines[3].last, undefined);
});

test("lines with nothing to show join the raw view of the next line", () => {
  const text = [
    JSON.stringify({ type: "thread.started", thread_id: "t" }),
    JSON.stringify({ type: "turn.started" }),
    JSON.stringify({ type: "item.started", item: { id: "1", type: "command_execution", command: "ls" } }),
    JSON.stringify({ type: "item.completed", item: { id: "1", type: "command_execution", command: "ls", exit_code: 0 } }),
    JSON.stringify({ type: "turn.started" }),
  ].join("\n");
  const { lines, total } = parseLog(text);
  assert.equal(total, 5);
  assert.equal(lines.length, 3);
  assert.equal(lines[1].n, 2);
  assert.equal(lines[1].last, 4);
  assert.equal(lines[1].raw.split("\n").length, 3);
  assert.deepEqual(lines[1].events.map((e) => e.kind), ["tool", "tool_result"]);
  // A silent last line is still shown, so nothing is lost.
  assert.deepEqual(lines[2].events, []);
});

test("unknown and broken lines are kept, never dropped", () => {
  const { lines, total } = parseLog('{"type":"mystery"}\nnot json at all\n\n');
  assert.equal(total, 2);
  assert.equal(lines[0].events[0].kind, "other");
  assert.equal(lines[1].events[0].kind, "other");
  assert.equal(lines[1].raw, "not json at all");
});

test("very long logs are capped but the total is reported", () => {
  const text = Array.from({ length: 50 }, () => '{"type":"x"}').join("\n");
  const { lines, total } = parseLog(text, 10);
  assert.equal(lines.length, 10);
  assert.equal(total, 50);
});
