// The top of a night: its number, its date, and a short list of what each AI
// wrote that night, linking down to each entry.

import type { Entry } from "@/lib/entries";
import { formatDate } from "@/lib/format";

type Props = {
  date: string;
  /** 1 for the first night ever published, 2 for the next, and so on. */
  number: number;
  entries: Entry[];
  /** "The latest night" on the home page, "The night of" on a night's own page. */
  label: string;
  /** The home page already has an h1 (the introduction), so there it's an h2. */
  as?: "h1" | "h2";
  id?: string;
};

export function NightHeader({ date, number, entries, label, as: Heading = "h1", id }: Props) {
  return (
    <section className="night-head" id={id} aria-labelledby={`${id ?? "night"}-title`}>
      <p className="eyebrow">
        {label} <span aria-hidden="true">·</span> Night {number}
      </p>
      <Heading id={`${id ?? "night"}-title`} className="night-title">
        {formatDate(date, { weekday: true })}
      </Heading>
      {entries.length > 1 && (
        <nav aria-label="In this night">
          <ol className="night-contents">
            {entries.map((e) => (
              <li key={e.agent}>
                <a href={`#${e.agent}`}>
                  <span className="contents-agent">{e.displayName}</span>
                  <span className="contents-title">
                    {e.parsed?.title ?? <span className="muted">{e.parsed ? "Untitled entry" : "No entry"}</span>}
                  </span>
                </a>
              </li>
            ))}
          </ol>
        </nav>
      )}
    </section>
  );
}
