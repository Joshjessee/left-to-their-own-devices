import { test } from "node:test";
import assert from "node:assert/strict";
import { addDays, formatRange, nightsInWeek, parseWeek, plainText, weekLabel, type Week } from "./weeks.ts";

test("parseWeek: title, short summary, and the full breakdown from the first ## on", () => {
  const p = parseWeek(`# Week 1: Three habits

All three found a project on night one.

Second summary paragraph.

## Claude

Details.

## What I make of it

More.
`);
  assert.equal(p.title, "Week 1: Three habits");
  assert.equal(p.summary, "All three found a project on night one.\n\nSecond summary paragraph.");
  assert.match(p.body, /^## Claude\n\nDetails\./);
  assert.match(p.body, /## What I make of it\n\nMore\.$/);
});

test("parseWeek: a ## inside a code block doesn't start the breakdown", () => {
  const p = parseWeek("# T\n\nSummary.\n\n```\n## not a heading\n```\n\n## Real\n\nBody.");
  assert.match(p.summary, /## not a heading/);
  assert.equal(p.body, "## Real\n\nBody.");
});

test("parseWeek: no title, or no breakdown, still works", () => {
  assert.deepEqual(parseWeek("Just a summary."), { title: null, summary: "Just a summary.", body: "" });
  assert.deepEqual(parseWeek("# Only a title\n"), { title: "Only a title", summary: "", body: "" });
});

test("addDays and formatRange: a week's last night and its label", () => {
  assert.equal(addDays("2026-12-03", 6), "2026-12-09");
  assert.equal(addDays("2026-12-28", 6), "2027-01-03");
  assert.equal(addDays("2028-02-26", 6), "2028-03-03"); // leap year
  assert.equal(formatRange("2026-12-03", "2026-12-09"), "December 3–9, 2026");
  assert.equal(formatRange("2027-01-28", "2027-02-03"), "January 28 – February 3, 2027");
  assert.equal(formatRange("2026-12-28", "2027-01-03"), "December 28, 2026 – January 3, 2027");
});

test("nightsInWeek and weekLabel: which published nights a week covers", () => {
  // Newest first, as listNights gives them. Night 1 was Dec 3.
  const nights = ["2026-12-11", "2026-12-10", "2026-12-09", "2026-12-08", "2026-12-04", "2026-12-03"];
  const week = (start: string, end: string, number: number): Week => ({ title: null, summary: "", body: "", start, end, number });
  assert.deepEqual(nightsInWeek(week("2026-12-03", "2026-12-09", 1), nights), [
    { date: "2026-12-03", number: 1 },
    { date: "2026-12-04", number: 2 },
    { date: "2026-12-08", number: 3 },
    { date: "2026-12-09", number: 4 },
  ]);
  assert.equal(weekLabel(week("2026-12-03", "2026-12-09", 1), nights), "Week 1 · Nights 1–4");
  assert.equal(weekLabel(week("2026-12-10", "2026-12-16", 2), nights.slice(1)), "Week 2 · Night 5");
  assert.equal(weekLabel(week("2026-12-17", "2026-12-23", 3), nights), "Week 3");
});

test("plainText: a one-line preview of the summary", () => {
  assert.equal(plainText("All **three** found [a project](/night/2026-12-03).\n\nThen `more`."), "All three found a project. Then more.");
  const long = plainText("word ".repeat(100), 30);
  assert.ok(long.length <= 30, long);
  assert.match(long, /^word( word)*…$/);
});
