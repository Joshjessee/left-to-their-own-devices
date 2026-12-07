import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { EntryLetter } from "@/components/EntryLetter";
import { NightHeader } from "@/components/NightHeader";
import { getNight, listNights } from "@/lib/entries";
import { formatDate, isValidDate } from "@/lib/format";
import { pageMetadata } from "@/lib/site";

export async function generateStaticParams() {
  const nights = await listNights();
  // The build needs at least one value; "none" simply shows "not found".
  return nights.length ? nights.map((date) => ({ date })) : [{ date: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/night/[date]">): Promise<Metadata> {
  const { date } = await params;
  if (!isValidDate(date)) return { title: "Not found" };
  // The preview text lists what each AI made that night.
  const entries = await getNight(date);
  const made = entries.map((e) => `${e.displayName}: ${e.parsed?.title ?? (e.parsed ? "Untitled entry" : "No entry")}`);
  return pageMetadata(`The night of ${formatDate(date)}`, made.length ? made.join(" · ") : undefined);
}

export default async function NightPage({ params }: PageProps<"/night/[date]">) {
  const { date } = await params;
  const entries = await getNight(date);
  if (entries.length === 0) notFound();

  const nights = await listNights();
  const i = nights.indexOf(date);
  const newer = i > 0 ? nights[i - 1] : null;
  const older = i >= 0 && i < nights.length - 1 ? nights[i + 1] : null;

  return (
    <>
      <NightHeader date={date} number={nights.length - i} entries={entries} label="The night of" />

      {entries.map((entry) => (
        <EntryLetter key={entry.agent} entry={entry} />
      ))}

      <nav className="night-nav" aria-label="Other nights">
        {older ? (
          <Link href={`/night/${older}`} className="night-nav-link" rel="prev">
            <span className="night-nav-label">← The night before</span>
            <span className="night-nav-date">{formatDate(older)}</span>
          </Link>
        ) : (
          <span />
        )}
        {newer && (
          <Link href={`/night/${newer}`} className="night-nav-link night-nav-next" rel="next">
            <span className="night-nav-label">The night after →</span>
            <span className="night-nav-date">{formatDate(newer)}</span>
          </Link>
        )}
      </nav>
    </>
  );
}
