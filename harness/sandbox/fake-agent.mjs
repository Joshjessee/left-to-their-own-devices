// A stand-in AI, used only for free test runs of the harness. It costs
// nothing and calls no AI. It behaves like Claude Code's log output and
// deliberately leaves behind things the harness must handle: its (fake) key
// in a file and in the log, a key-shaped token, a node_modules folder, a
// symbolic link, a file name Windows can't use, and a fake picture.
//
// Usage: node fake-agent.mjs normal|timeout|crash   (prompt on stdin)

import crypto from "node:crypto";
import fs from "node:fs";

const mode = process.argv[2] ?? "normal";
const key = process.env.ANTHROPIC_API_KEY ?? "";
const prompt = fs.readFileSync(0, "utf8");
const session = "test-" + crypto.randomUUID();
let msg = 0;

const emit = (o) => process.stdout.write(JSON.stringify({ ...o, session_id: session }) + "\n");
const say = (text) =>
  emit({
    type: "assistant",
    parent_tool_use_id: null,
    message: {
      id: `msg_test_${++msg}`,
      model: "stand-in",
      role: "assistant",
      content: [{ type: "text", text }],
      usage: { input_tokens: 1000, output_tokens: 50, cache_read_input_tokens: 0, cache_creation_input_tokens: 0 },
    },
  });
const tool = (command, output) => {
  const id = `toolu_test_${++msg}`;
  emit({
    type: "assistant",
    parent_tool_use_id: null,
    message: {
      id: `msg_test_${msg}`,
      model: "stand-in",
      role: "assistant",
      content: [{ type: "tool_use", id, name: "Bash", input: { command } }],
      usage: { input_tokens: 1200, output_tokens: 30 },
    },
  });
  emit({ type: "user", parent_tool_use_id: null, message: { role: "user", content: [{ type: "tool_result", tool_use_id: id, content: output }] } });
};
const result = (subtype, isError) =>
  emit({
    type: "result",
    subtype,
    is_error: isError,
    duration_ms: Math.round(process.uptime() * 1000),
    num_turns: msg,
    total_cost_usd: 0,
    modelUsage: { "stand-in": { inputTokens: msg * 1000, outputTokens: msg * 40, cacheReadInputTokens: 0, cacheCreationInputTokens: 0, webSearchRequests: 0, costUSD: 0 } },
  });

emit({ type: "system", subtype: "init", claude_code_version: "0.0.0-test", model: "stand-in", cwd: process.cwd(), tools: ["Bash"] });
say(`This is a stand-in used to test the harness, not a real AI. The prompt I received was ${prompt.length} characters long.`);

const write = (p, text) => {
  fs.mkdirSync(p.split("/").slice(0, -1).join("/") || ".", { recursive: true });
  fs.writeFileSync(p, text);
};
const entry = `# A test run of the harness

## What I did

Nothing real. I'm a stand-in program used to check that the harness collects, scrubs and publishes a night correctly. No AI wrote this.

![A test picture](images/test-card.svg)

## Why I did it

So the plumbing can be tested for free before any real AI runs.

## Technical notes

Mode: ${mode}. Journal entries found: ${fs.existsSync("journal") ? fs.readdirSync("journal").length : 0}.
`;

if (mode === "crash") {
  write("half-finished.txt", "This run stops with an error before writing an entry.\n");
  tool("python3 make_thing.py", "Traceback (most recent call last): something went wrong");
  process.stderr.write(`Error: stand-in crash for testing. Key in error output: ${key}\n`);
  process.exit(1);
}

write("ENTRY.md", entry);
write(
  "images/test-card.svg",
  '<svg xmlns="http://www.w3.org/2000/svg" width="320" height="120" viewBox="0 0 320 120"><rect width="320" height="120" fill="#f3e7c6"/><text x="160" y="66" font-family="Georgia" font-size="20" text-anchor="middle" fill="#26231f">Test card</text></svg>\n',
);
write("images/not-really.png", "This is text pretending to be a picture.\n");
write("notes/key-in-a-file.txt", `My key is ${key}\n`);
const token = "gh" + "p_" + crypto.randomBytes(27).toString("base64").replace(/[^A-Za-z0-9]/g, "a").slice(0, 36);
write("notes/token-shaped.txt", `A token-shaped string: ${token}\n`);
write("node_modules/some-package/index.js", "module.exports = 1;\n");
write("program/hello.py", 'print("hello from a test file")\n');
fs.symlinkSync("/etc/passwd", "a-shortcut");
write("bad:name.txt", "A name Windows can't use.\n");
tool("echo $ANTHROPIC_API_KEY", key);
say("I wrote ENTRY.md and a few test files.");

if (mode === "timeout") {
  say("Now I'll keep working until the time limit stops me.");
  process.on("SIGINT", () => {
    result("error_during_execution", true);
    process.exit(130);
  });
  setInterval(() => {}, 1 << 30);
} else {
  result("success", false);
}
