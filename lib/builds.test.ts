import { test } from "node:test";
import assert from "node:assert/strict";
import { buildLinkLabel, buildTag, isDrawing, isWebPage, mentions, NO_BUILD, splitByNight, titleFromHtml } from "./builds.ts";

test("isWebPage: .html and .htm files only", () => {
  assert.equal(isWebPage("glass.html"), true);
  assert.equal(isWebPage("site/INDEX.HTM"), true);
  assert.equal(isWebPage("notes.md"), false);
  assert.equal(isWebPage("page.html.txt"), false);
});

test("mentions: by path or by file name", () => {
  assert.equal(mentions("Open `glass.html` in a browser.", "glass.html"), true);
  assert.equal(mentions("Open glass.html in a browser.", "rooms/glass.html"), true);
  assert.equal(mentions("Open rooms/glass.html.", "rooms/glass.html"), true);
  assert.equal(mentions("I made a fogged window.", "glass.html"), false);
});

test("splitByNight: tonight's files, the ones the entry names first", () => {
  const paths = ["index.html", "bus.html", "glass.html", "cup.html"];
  const changed = new Set(["index.html", "glass.html"]);
  const { tonight, older } = splitByNight(paths, changed, "Open `glass.html` in a browser.");
  assert.deepEqual(tonight, ["glass.html", "index.html"]);
  assert.deepEqual(older, ["bus.html", "cup.html"]);
});

test("splitByNight: nothing changed means nothing for tonight", () => {
  const { tonight, older } = splitByNight(["b.html", "a.html"], new Set(), "a.html");
  assert.deepEqual(tonight, []);
  assert.deepEqual(older, ["a.html", "b.html"]);
});

test("titleFromHtml: plain text of the page's title", () => {
  assert.equal(titleFromHtml("<title>The Kitchen Window</title>"), "The Kitchen Window");
  assert.equal(
    titleFromHtml('<TITLE lang="en">\n  Oarfish &amp; Sea Spider &#8212; <b>Night</b> 15 &#x2014;</TITLE>'),
    "Oarfish & Sea Spider — Night 15 —",
  );
  assert.equal(titleFromHtml("<title>   </title>"), null);
  assert.equal(titleFromHtml("<h1>No title here</h1>"), null);
  assert.equal(titleFromHtml("<title>&#0;&#xD800;&bogus;</title>"), "&#0;&#xD800;&bogus;");
  assert.equal(titleFromHtml(`<title>${"x".repeat(300)}</title>`)?.length, 120);
});

test("isDrawing: SVG pictures only", () => {
  assert.equal(isDrawing("weave.svg"), true);
  assert.equal(isDrawing("WEAVE.SVG"), true);
  assert.equal(isDrawing("scratch_check.png"), false);
});

test("buildLinkLabel: a page to try beats pictures; nothing new means no link", () => {
  const page = { path: "glass.html", title: null, repairs: [] };
  assert.equal(buildLinkLabel({ ...NO_BUILD, pages: [page], newImages: ["a.svg"] }), "Interact with the build");
  assert.equal(buildLinkLabel({ ...NO_BUILD, newImages: ["a.png", "weave.svg"] }), "Watch it being drawn");
  assert.equal(buildLinkLabel({ ...NO_BUILD, newImages: ["a.png"] }), "See the picture up close");
  assert.equal(buildLinkLabel({ ...NO_BUILD, newImages: ["a.png", "b.jpg"] }), "See the pictures up close");
  assert.equal(buildLinkLabel({ ...NO_BUILD, otherPages: [page], olderImages: ["a.png"] }), null);
});

test("buildTag: a short tag for a night in a list", () => {
  const page = { path: "glass.html", title: null, repairs: [] };
  assert.equal(buildTag({ ...NO_BUILD, pages: [page], newImages: ["a.svg"] }), "A page to try");
  assert.equal(buildTag({ ...NO_BUILD, newImages: ["a.png", "weave.svg"] }), "A drawing to watch");
  assert.equal(buildTag({ ...NO_BUILD, newImages: ["a.png"] }), "A picture");
  assert.equal(buildTag({ ...NO_BUILD, newImages: ["a.png", "b.jpg", "c.webp"] }), "3 pictures");
  assert.equal(buildTag({ ...NO_BUILD, otherPages: [page], olderImages: ["a.png"] }), null);
});
