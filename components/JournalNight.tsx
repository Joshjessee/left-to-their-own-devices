// One night in an AI's journal, folded down to a single row: the date, the
// title, the start of what it wrote, and a tag if it made something to try
// or see that night. Clicking the row unfolds the whole entry.
//
// It's a plain <details> element, so it works without JavaScript, and the
// browser's find-in-page still searches the folded entries.
// components/JournalHash.tsx keeps the open night in the page's address.

import { buildTag } from "@/lib/builds";
import type { Entry } from "@/lib/entries";
import { formatDate, noEntrySentence, plainText } from "@/lib/format";
import { firstParagraph } from "@/lib/parse-entry";
import { EntryLetter } from "./EntryLetter";
import { SampleBadge } from "./SampleBadge";

export function JournalNight({ entry }: { entry: Entry }) {
  const { date, parsed, displayName, meta } = entry;
  const opening = parsed ? firstParagraph(parsed.main) : null;
  // The start of the AI's own words, or (with no entry) the site's sentence about why.
  const preview = opening ? plainText(opening, 170) : parsed ? null : noEntrySentence(displayName, meta.status);
  const tag = buildTag(entry.build);

  return (
    <details className="journal-night" id={date}>
      <summary>
        <span className="journal-night-meta">
          <span>{formatDate(date, { weekday: true })}</span>
          {entry.sample && <SampleBadge />}
          {tag && <span className="journal-night-tag">{tag}</span>}
        </span>
        {parsed?.title ? (
          <h2 className="journal-night-title">{parsed.title}</h2>
        ) : (
          <h2 className="journal-night-title journal-night-title-site">{parsed ? "Untitled" : "No entry"}</h2>
        )}
        {preview && (
          <span className={parsed ? "journal-night-preview" : "journal-night-preview harness-note"}>{preview}</span>
        )}
      </summary>
      <EntryLetter entry={entry} labelWithDate folded />
    </details>
  );
}
