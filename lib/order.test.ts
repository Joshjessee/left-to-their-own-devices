import { test } from "node:test";
import assert from "node:assert/strict";
import { orderForDate } from "./order.ts";

const agents = ["claude", "codex", "gemini"];
const id = (s: string) => s;

test("same date always gives the same order, whatever the input order", () => {
  const a = orderForDate("2026-12-02", agents, id);
  const b = orderForDate("2026-12-02", [...agents].reverse(), id);
  assert.deepEqual(a, b);
  assert.deepEqual([...a].sort(), agents);
});

test("over a year, each agent goes first roughly a third of the time", () => {
  const firsts: Record<string, number> = { claude: 0, codex: 0, gemini: 0 };
  for (let m = 1; m <= 12; m++) {
    for (let d = 1; d <= 28; d++) {
      const date = `2027-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`;
      firsts[orderForDate(date, agents, id)[0]]++;
    }
  }
  const total = 12 * 28;
  for (const [agent, n] of Object.entries(firsts)) {
    const share = n / total;
    assert.ok(share > 0.25 && share < 0.42, `${agent} first ${(share * 100).toFixed(0)}% of nights`);
  }
});
