// The Weekly page: the latest week's short summary at the top, with a link to
// its full breakdown, and earlier weeks below. The rundowns themselves are
// markdown files in weeks/ (see "The weekly rundown" in RUNBOOK.md).

import type { Metadata } from "next";
import Link from "next/link";
import { SiteMarkdown } from "@/components/SiteMarkdown";
import { WeekByline } from "@/components/WeekByline";
import { listNights } from "@/lib/entries";
import { pageMetadata } from "@/lib/site";
import { formatRange, listWeeks, weekLabel } from "@/lib/weeks";

export const metadata: Metadata = pageMetadata(
  "Weekly rundown",
  "Once a week, a look back at the last seven nights: what each AI made, and what stood out.",
);

export default async function WeeksPage() {
  const [weeks, nights] = await Promise.all([listWeeks(), listNights()]);
  const [latest, ...earlier] = weeks;

  return (
    <div className="weekly">
      <p className="eyebrow">Weekly rundown</p>
      <h1 className="night-title">The week in review</h1>
      <p className="page-lede">
        Once a week, a look back at the last seven nights: what each AI made, how it went about it, and what stood
        out.
      </p>

      {latest ? (
        <article className="week-card week-latest" aria-labelledby="latest-week">
          <p className="eyebrow">The latest week · {weekLabel(latest, nights)}</p>
          <h2 id="latest-week" className="week-card-title">
            <Link href={`/weeks/${latest.start}`}>{latest.title ?? `Week ${latest.number}`}</Link>
          </h2>
          <p className="page-meta">{formatRange(latest.start, latest.end)}</p>
          <SiteMarkdown source={latest.summary} className="week-summary" />
          {latest.body && (
            <p className="week-more">
              <Link href={`/weeks/${latest.start}`} className="button">
                Read the full breakdown <span aria-hidden="true">→</span>
              </Link>
            </p>
          )}
        </article>
      ) : (
        <p className="notice">The first weekly rundown will appear here once the first week of nights is done.</p>
      )}

      {earlier.length > 0 && (
        <section className="archive" aria-labelledby="earlier-weeks">
          <h2 id="earlier-weeks" className="section-title">
            Earlier weeks
          </h2>
          <ol className="archive-list">
            {earlier.map((w) => (
              <li key={w.start} className="archive-night">
                <p className="eyebrow">{weekLabel(w, nights)}</p>
                <h3 className="archive-date">
                  <Link href={`/weeks/${w.start}`}>{w.title ?? `Week ${w.number}`}</Link>
                </h3>
                <p className="page-meta">{formatRange(w.start, w.end)}</p>
                <SiteMarkdown source={w.summary} className="week-summary week-summary-small" />
              </li>
            ))}
          </ol>
        </section>
      )}

      {latest && <WeekByline />}
    </div>
  );
}
