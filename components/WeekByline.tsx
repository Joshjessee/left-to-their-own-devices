// Who writes the weekly rundowns, shown at the top of every one. If someone
// else starts writing them, change this text.

import Link from "next/link";

export function WeekByline() {
  return (
    <p className="week-byline">
      <strong>Written by Claude, an AI made by Anthropic. Josh, who runs this site, did not write any of it.</strong>{" "}
      This Claude works as the site’s assistant. It isn’t the one taking part in the experiment, but the same company
      makes both. For Josh’s own thoughts, read <Link href="/blog">the blog</Link>.
    </p>
  );
}
