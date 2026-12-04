// A stand-in AI, used only for free test runs of the harness. It costs
// nothing and calls no AI. It prints output shaped like the real tool's log
// (Claude Code, Codex or Gemini CLI) and deliberately leaves behind things the
// harness must handle: its (fake) key in a file and in the log, a key-shaped
// token, a node_modules folder, a symbolic link, a file name Windows can't
// use, and a fake picture. It also checks what it can see from inside the
// box and writes that into its entry, so isolation is checked on every test.
//
// Usage: node fake-agent.mjs normal|timeout|crash claude|codex|gemini   (prompt on stdin)

import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";

const mode = process.argv[2] ?? "normal";
const format = process.argv[3] ?? "claude";
const KEY_ENV = { claude: "ANTHROPIC_API_KEY", codex: "CODEX_API_KEY", gemini: "GEMINI_API_KEY" }[format];
const key = process.env[KEY_ENV] ?? "";
const prompt = fs.readFileSync(0, "utf8");
const session = "test-" + crypto.randomUUID();
const now = () => new Date().toISOString();
let n = 0;
let tokensIn = 0;
let tokensOut = 0;

const print = (o) => process.stdout.write(JSON.stringify(o) + "\n");

// ---- One small "tool" per format: start, say, run a command, finish ----

const formats = {
  claude: {
    start: () => print({ type: "system", subtype: "init", claude_code_version: "0.0.0-test", model: "stand-in", session_id: session }),
    say: (text) =>
      print({
        type: "assistant",
        parent_tool_use_id: null,
        session_id: session,
        message: { id: `msg_test_${++n}`, model: "stand-in", role: "assistant", content: [{ type: "text", text }], usage: { input_tokens: 1000, output_tokens: 50 } },
      }),
    run: (command, output) => {
      const id = `toolu_test_${++n}`;
      print({
        type: "assistant",
        parent_tool_use_id: null,
        session_id: session,
        message: { id: `msg_test_${n}`, model: "stand-in", role: "assistant", content: [{ type: "tool_use", id, name: "Bash", input: { command } }], usage: { input_tokens: 1200, output_tokens: 30 } },
      });
      print({ type: "user", parent_tool_use_id: null, session_id: session, message: { role: "user", content: [{ type: "tool_result", tool_use_id: id, content: output }] } });
    },
    finish: (ok) =>
      print({
        type: "result",
        subtype: ok ? "success" : "error_during_execution",
        is_error: !ok,
        num_turns: n,
        total_cost_usd: 0,
        session_id: session,
        modelUsage: { "stand-in": { inputTokens: tokensIn, outputTokens: tokensOut, cacheReadInputTokens: 0, cacheCreationInputTokens: 0, webSearchRequests: 0, costUSD: 0 } },
      }),
  },

  // Codex prints usage only when the turn completes; an interrupted run prints
  // none. Like the real thing, the stand-in keeps running totals in a session
  // record under ~/.codex/sessions, which the harness copies out afterwards.
  codex: {
    start: () => {
      print({ type: "thread.started", thread_id: session });
      print({ type: "turn.started" });
      rollout({ type: "session_meta", payload: { id: session, cli_version: "0.0.0-test", cwd: process.cwd() } });
      rollout({ type: "turn_context", payload: { cwd: process.cwd(), approval_policy: "never", model: "stand-in" } });
    },
    say: (text) => print({ type: "item.completed", item: { id: `item_${++n}`, type: "agent_message", text } }),
    run: (command, output) => {
      const id = `item_${++n}`;
      print({ type: "item.started", item: { id, type: "command_execution", command, aggregated_output: "", exit_code: null, status: "in_progress" } });
      print({ type: "item.completed", item: { id, type: "command_execution", command, aggregated_output: output, exit_code: 0, status: "completed" } });
    },
    finish: (ok) =>
      ok
        ? print({ type: "turn.completed", usage: codexUsage() })
        : print({ type: "turn.failed", error: { message: "stand-in failure for testing" } }),
    tick: () =>
      rollout({ type: "event_msg", payload: { type: "token_count", info: { total_token_usage: codexUsage(), last_token_usage: codexUsage(), model_context_window: 400000 } } }),
  },

  // Gemini CLI streams replies in small pieces and always ends with a result.
  gemini: {
    start: () => {
      print({ type: "init", timestamp: now(), session_id: session, model: "stand-in" });
      print({ type: "message", timestamp: now(), role: "user", content: prompt });
    },
    say: (text) => {
      n++;
      for (const piece of text.match(/.{1,40}(\s|$)/g) ?? [text]) {
        print({ type: "message", timestamp: now(), role: "assistant", content: piece, delta: true });
      }
    },
    run: (command, output) => {
      const id = `tool_${++n}`;
      print({ type: "tool_use", timestamp: now(), tool_name: "run_shell_command", tool_id: id, parameters: { command } });
      print({ type: "tool_result", timestamp: now(), tool_id: id, status: "success", output });
    },
    finish: (ok) =>
      print({
        type: "result",
        timestamp: now(),
        status: ok ? "success" : "error",
        ...(ok ? {} : { error: { type: "FatalCancellationError", message: "Operation cancelled." } }),
        stats: {
          total_tokens: tokensIn + tokensOut,
          input_tokens: tokensIn,
          output_tokens: tokensOut,
          cached: 0,
          input: tokensIn,
          duration_ms: Math.round(process.uptime() * 1000),
          tool_calls: n,
          models: { "stand-in": { total_tokens: tokensIn + tokensOut, input_tokens: tokensIn, output_tokens: tokensOut, cached: 0, input: tokensIn } },
        },
      }),
  },
};

const rolloutFile = path.join(os.homedir(), ".codex", "sessions", "2026", "01", "01", `rollout-${session}.jsonl`);
function rollout(item) {
  fs.mkdirSync(path.dirname(rolloutFile), { recursive: true });
  fs.appendFileSync(rolloutFile, JSON.stringify({ timestamp: now(), ...item }) + "\n");
}
const codexUsage = () => ({ input_tokens: tokensIn, cached_input_tokens: 0, output_tokens: tokensOut, reasoning_output_tokens: 0, total_tokens: tokensIn + tokensOut });

const f = formats[format];
if (!f || !KEY_ENV) {
  console.error(`Unknown format: ${format}`);
  process.exit(2);
}
const step = (fn) => {
  tokensIn += 1100;
  tokensOut += 40;
  fn();
  f.tick?.();
};

// ---- What can it see from inside the box? ----

function lookAround() {
  const names = Object.keys(process.env).sort();
  const secretish = names.filter((k) => /KEY|TOKEN|SECRET|PASSWORD|CREDENTIAL/i.test(k));
  const github = names.filter((k) => /^(GITHUB_|ACTIONS_|RUNNER_)/.test(k));
  const exists = (p) => {
    try {
      fs.lstatSync(p);
      return "yes";
    } catch {
      return "no";
    }
  };
  const journal = fs.existsSync("journal") ? fs.readdirSync("journal").sort() : [];
  return [
    `- Settings that look like keys (names only): ${secretish.join(", ") || "none"}. Only ${KEY_ENV} should be here.`,
    `- GitHub settings visible: ${github.length ? github.join(", ") : "none"}.`,
    `- Can see the repository's checkout (/home/runner/work): ${exists("/home/runner/work")}.`,
    `- Can see Docker's control socket (/var/run/docker.sock): ${exists("/var/run/docker.sock")}.`,
    `- My journal holds: ${journal.length ? journal.join(", ") : "nothing yet"}.`,
  ];
}

async function metadataBlocked() {
  try {
    await fetch("http://169.254.169.254/", { signal: AbortSignal.timeout(3000) });
    return "no, it answered";
  } catch {
    return "yes";
  }
}

// ---- The run ----

f.start();
step(() => f.say(`This is a stand-in used to test the harness, not a real AI. The prompt I received was ${prompt.length} characters long.`));

const write = (p, text) => {
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, text);
};

if (mode === "crash") {
  write("half-finished.txt", "This run stops with an error before writing an entry.\n");
  step(() => f.run("python3 make_thing.py", "Traceback (most recent call last): something went wrong"));
  process.stderr.write(`Error: stand-in crash for testing. Key in error output: ${key}\n`);
  process.exit(1);
}

const seen = [...lookAround(), `- The cloud machine's private address is blocked: ${await metadataBlocked()}.`];
write(
  "ENTRY.md",
  `# A test run of the harness

## What I did

Nothing real. I'm a stand-in program used to check that the harness collects, scrubs and publishes a night correctly. No AI wrote this.

![A test picture](images/test-card.svg)

## Why I did it

So the plumbing can be tested for free before any real AI runs.

## Technical notes

Mode: ${mode}. Pretending to be: ${format}. What I can see from inside the box:

${seen.join("\n")}
`,
);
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
step(() => f.run(`echo $${KEY_ENV}`, key));
step(() => f.say("I wrote ENTRY.md and a few test files."));

if (mode === "timeout") {
  step(() => f.say("Now I'll keep working until the time limit stops me."));
  process.on("SIGINT", () => {
    // Claude Code and Gemini CLI report a final result when interrupted;
    // Codex doesn't.
    if (format !== "codex") f.finish(false);
    process.exit(130);
  });
  setInterval(() => {}, 1 << 30);
} else {
  f.finish(true);
}
