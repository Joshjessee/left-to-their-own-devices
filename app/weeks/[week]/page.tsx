// One week's full breakdown: the short summary, then the details, then a
// list of the nights it covers, linking to each one.

import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { SiteMarkdown } from "@/components/SiteMarkdown";
import { WeekByline } from "@/components/WeekByline";
import { getNight, listNights } from "@/lib/entries";
import { formatDate } from "@/lib/format";
import { pageMetadata } from "@/lib/site";
import { formatRange, getWeek, listWeeks, nightsInWeek, plainText, weekLabel } from "@/lib/weeks";

export async function generateStaticParams() {
  const weeks = await listWeeks();
  // The build needs at least one value; "none" simply shows "not found".
  return weeks.length ? weeks.map((w) => ({ week: w.start })) : [{ week: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/weeks/[week]">): Promise<Metadata> {
  const week = await getWeek((await params).week);
  if (!week) return { title: "Not found" };
  return pageMetadata(week.title ?? `Week ${week.number}`, plainText(week.summary) || undefined);
}

export default async function WeekPage({ params }: PageProps<"/weeks/[week]">) {
  const week = await getWeek((await params).week);
  if (!week) notFound();

  const [weeks, nights] = await Promise.all([listWeeks(), listNights()]);
  const covered = await Promise.all(
    nightsInWeek(week, nights).map(async (n) => ({ ...n, entries: await getNight(n.date) })),
  );
  const i = weeks.findIndex((w) => w.start === week.start);
  const newer = i > 0 ? weeks[i - 1] : null;
  const older = i < weeks.length - 1 ? weeks[i + 1] : null;

  return (
    <article className="weekly week-page">
      <p className="eyebrow">Weekly rundown · {weekLabel(week, nights)}</p>
      <h1 className="night-title">{week.title ?? `Week ${week.number}`}</h1>
      <p className="page-meta">{formatRange(week.start, week.end)}</p>

      <SiteMarkdown source={week.summary} className="week-summary" />
      {week.body && <SiteMarkdown source={week.body} className="week-body" />}

      {covered.length > 0 && (
        <section className="week-nights" aria-labelledby="week-nights">
          <h2 id="week-nights">The nights in this week</h2>
          <ol className="archive-list">
            {covered.map((night) => (
              <li key={night.date} className="archive-night">
                <p className="eyebrow">Night {night.number}</p>
                <h3 className="archive-date">
                  <Link href={`/night/${night.date}`}>{formatDate(night.date, { weekday: true })}</Link>
                </h3>
                <ul className="archive-entries">
                  {night.entries.map((e) => (
                    <li key={e.agent}>
                      <span className="archive-agent">{e.displayName}</span>
                      <Link href={`/night/${night.date}#${e.agent}`} className="archive-title">
                        {e.parsed?.title ?? (e.parsed ? "Untitled entry" : "No entry")}
                      </Link>
                    </li>
                  ))}
                </ul>
              </li>
            ))}
          </ol>
        </section>
      )}

      <WeekByline />

      <nav className="night-nav" aria-label="Other weeks">
        {older ? (
          <Link href={`/weeks/${older.start}`} className="night-nav-link" rel="prev">
            <span className="night-nav-label">← The week before</span>
            <span className="night-nav-date">{older.title ?? `Week ${older.number}`}</span>
          </Link>
        ) : (
          <Link href="/weeks" className="night-nav-link">
            <span className="night-nav-label">← Back to</span>
            <span className="night-nav-date">All weekly rundowns</span>
          </Link>
        )}
        {newer && (
          <Link href={`/weeks/${newer.start}`} className="night-nav-link night-nav-next" rel="next">
            <span className="night-nav-label">The week after →</span>
            <span className="night-nav-date">{newer.title ?? `Week ${newer.number}`}</span>
          </Link>
        )}
      </nav>
    </article>
  );
}
