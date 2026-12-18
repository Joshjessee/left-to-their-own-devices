// Reads the experiment's settings: which AIs take part, the shared harness
// settings, and the nightly prompt (straight from prompts/nightly.md, so the
// About page can never drift from what the AIs actually receive).

import fs from "node:fs";
import path from "node:path";

const ROOT = process.cwd();

export type AgentConfig = {
  id: string;
  display_name: string;
  company: string;
  cli: string;
  cli_package?: string;
  cli_version: string | null;
  model_name: string;
  model_id: string | null;
};

export type HarnessConfig = {
  time_limit_minutes: number;
  per_run_budget_usd: number;
  max_entry_mb: number;
  allowed_image_extensions: string[];
};

function readJson<T>(file: string): T {
  return JSON.parse(fs.readFileSync(file, "utf8")) as T;
}

export async function loadAgents(): Promise<AgentConfig[]> {
  "use cache";
  const dir = path.join(ROOT, "agents");
  return fs
    .readdirSync(dir)
    .filter((f) => f.endsWith(".json"))
    .map((f) => readJson<AgentConfig>(path.join(dir, f)))
    .sort((a, b) => a.display_name.localeCompare(b.display_name));
}

export async function loadHarnessConfig(): Promise<HarnessConfig> {
  "use cache";
  return readJson<HarnessConfig>(path.join(ROOT, "harness", "config.json"));
}

export type PromptVersion = { version: number; text: string };

/** The current nightly prompt (with the time limit filled in, and a placeholder for the date) and any past versions. */
export async function loadPrompt(): Promise<{ current: PromptVersion; past: PromptVersion[] }> {
  "use cache";
  const { time_limit_minutes } = await loadHarnessConfig();
  // {TONIGHT} is filled in with the date each night, so the page shows a placeholder.
  const fill = (t: string) =>
    t.replaceAll("{TIME_LIMIT}", String(time_limit_minutes)).replaceAll("{TONIGHT}", "[tonight's date]").trim();
  const { version } = readJson<{ version: number }>(path.join(ROOT, "prompts", "prompt.json"));
  const current = { version, text: fill(fs.readFileSync(path.join(ROOT, "prompts", "nightly.md"), "utf8")) };

  const historyDir = path.join(ROOT, "prompts", "history");
  const past: PromptVersion[] = fs.existsSync(historyDir)
    ? fs
        .readdirSync(historyDir)
        .map((f) => ({ f, m: /^v(\d+)\.md$/.exec(f) }))
        .filter((x): x is { f: string; m: RegExpExecArray } => x.m !== null)
        .map(({ f, m }) => ({ version: Number(m[1]), text: fill(fs.readFileSync(path.join(historyDir, f), "utf8")) }))
        .sort((a, b) => b.version - a.version)
    : [];

  return { current, past };
}
