import { test } from "node:test";
import assert from "node:assert/strict";
import { formatCost, formatDate, formatDuration, formatNumber, formatTimestamp, isValidDate, plainText } from "./format.ts";
import { isSafeRelativePath, isValidAgentId, mediaUrl } from "./paths.ts";

test("formatDate with and without weekday", () => {
  assert.equal(formatDate("2026-12-02"), "December 2, 2026");
  assert.equal(formatDate("2026-12-02", { weekday: true }), "Wednesday, December 2, 2026");
  assert.equal(formatDate("2024-02-29", { weekday: true }), "Thursday, February 29, 2024");
});

test("isValidDate rejects impossible dates and junk", () => {
  assert.ok(isValidDate("2028-02-29"));
  assert.ok(!isValidDate("2027-02-29"));
  assert.ok(!isValidDate("2026-13-01"));
  assert.ok(!isValidDate("../../etc"));
});

test("durations, costs, numbers, timestamps", () => {
  assert.equal(formatDuration(47), "47 seconds");
  assert.equal(formatDuration(1200), "20 minutes");
  assert.equal(formatDuration(982), "16 minutes 22 seconds");
  assert.equal(formatDuration(61), "1 minute 1 second");
  assert.equal(formatCost(1.42), "$1.42");
  assert.equal(formatCost(0.004), "less than 1 cent");
  assert.equal(formatCost(undefined), "unknown");
  assert.equal(formatNumber(412330), "412,330");
  assert.equal(formatTimestamp("2026-12-03T08:07:41Z"), "08:07 UTC on December 3, 2026");
});

test("URL values are checked before touching the disk", () => {
  assert.ok(isValidAgentId("claude"));
  assert.ok(!isValidAgentId("../claude"));
  assert.ok(!isValidAgentId("Claude"));
  assert.ok(isSafeRelativePath(["notes", "ideas.md"]));
  assert.ok(!isSafeRelativePath(["..", "secret"]));
  assert.ok(!isSafeRelativePath(["a\\b"]));
  assert.ok(!isSafeRelativePath([]));
  assert.equal(mediaUrl("2026-12-02", "claude", "images", "two words.svg"), "/media/2026-12-02/claude/images/two%20words.svg");
});

test("plainText: formatting marks go, but marks inside words stay as written", () => {
  assert.equal(plainText("I fixed images/scratch_check.png and the *Archipelago*, at __four__ miles."), "I fixed images/scratch_check.png and the Archipelago, at four miles.");
  assert.equal(plainText("## A heading\nLearning C# and a > b"), "A heading Learning C# and a > b");
  assert.equal(plainText("> a quoted *line*"), "a quoted line");
  assert.equal(plainText("one two three four five six", 12), "one two…");
});
