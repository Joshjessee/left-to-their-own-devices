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
