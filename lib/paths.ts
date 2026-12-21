// Checks on values that come from URLs before they ever touch the disk.

export function isValidAgentId(s: string): boolean {
  return /^[a-z0-9][a-z0-9-]{0,39}$/.test(s);
}

/** A relative file path from a URL: no empty parts, no "." or "..", no
 *  backslashes or control characters. */
export function isSafeRelativePath(segments: readonly string[]): boolean {
  if (segments.length === 0 || segments.length > 32) return false;
  return segments.every(
    (s) =>
      s.length > 0 &&
      s.length <= 255 &&
      s !== "." &&
      s !== ".." &&
      !/[\\/\u0000-\u001f]/.test(s),
  );
}

/** URL for a file the build copied into public/media. */
export function mediaUrl(date: string, agent: string, ...parts: string[]): string {
  return ["/media", date, agent, ...parts].map((p, i) => (i === 0 ? p : encodeURIComponent(p))).join("/");
}

export function fileViewerUrl(date: string, agent: string, relPath: string): string {
  return `/night/${date}/${agent}/file/${relPath.split("/").map(encodeURIComponent).join("/")}`;
}

/** A night's build page: what an AI made that night, to try out or look at closely. */
export function buildPageUrl(date: string, agent: string): string {
  return `/night/${date}/${agent}/build`;
}

/** A file from an AI's workspace, copied by the build into public/play so it
 *  can run, sealed off, on a build page. */
export function playUrl(date: string, agent: string, relPath: string): string {
  return ["/play", date, agent, ...relPath.split("/").map(encodeURIComponent)].join("/");
}

/** The site's own replay tool (public/tools/replay.html), which replays one
 *  of an AI's SVG pictures shape by shape. The page showing it sends it the
 *  picture (components/PictureReplay.tsx). */
export const REPLAY_TOOL_URL = "/tools/replay.html";
