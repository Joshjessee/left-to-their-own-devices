import { test } from "node:test";
import assert from "node:assert/strict";
import { parsePost } from "./blog.ts";

test("parsePost: date and address from the file name, title and body from the text", () => {
  const p = parsePost("2026-12-21-my-first-post.md", "# My title\n\n## Start\n\nHello *there*.\n\n## More\n\nBye.\n");
  assert.deepEqual(p, {
    slug: "my-first-post",
    date: "2026-12-21",
    title: "My title",
    body: "## Start\n\nHello *there*.\n\n## More\n\nBye.",
    excerpt: "Hello there. Bye.",
  });
});

test("parsePost: text before the first section is kept", () => {
  const p = parsePost("2026-12-21-a.md", "# T\n\nIntro.\n\n## One\n\nBody.");
  assert.equal(p?.body, "Intro.\n\n## One\n\nBody.");
});

test("parsePost: files not named like a post are left out", () => {
  for (const name of ["notes.md", "2026-12-21.md", "2026-13-40-bad-date.md", "2026-12-21-Has Spaces.md"]) {
    assert.equal(parsePost(name, "# T"), null, name);
  }
});
