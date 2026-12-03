import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { EntryLetter } from "@/components/EntryLetter";
import { getNight, listNights } from "@/lib/entries";
import { formatDate, isValidDate } from "@/lib/format";

export async function generateStaticParams() {
  const nights = await listNights();
  // The build needs at least one value; "none" simply shows "not found".
  return nights.length ? nights.map((date) => ({ date })) : [{ date: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/night/[date]">): Promise<Metadata> {
  const { date } = await params;
  return { title: isValidDate(date) ? `The night of ${formatDate(date)}` : "Not found" };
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
      <section className="intro">
        <p className="eyebrow">The night of</p>
        <h1 className="night-title">{formatDate(date, { weekday: true })}</h1>
      </section>

      {entries.map((entry) => (
        <EntryLetter key={entry.agent} entry={entry} />
      ))}

      <nav className="night-nav" aria-label="Other nights">
        <span>{older && <Link href={`/night/${older}`}>← {formatDate(older)}</Link>}</span>
        <span>{newer && <Link href={`/night/${newer}`}>{formatDate(newer)} →</Link>}</span>
      </nav>
    </>
  );
}
