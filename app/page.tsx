import Link from "next/link";
import { EntryLetter } from "@/components/EntryLetter";
import { HomeIntro } from "@/components/HomeIntro";
import { NightHeader } from "@/components/NightHeader";
import { loadAgents, loadHarnessConfig } from "@/lib/config";
import { getNight, listNights } from "@/lib/entries";
import { formatDate } from "@/lib/format";

export default async function Home() {
  const [nights, agents, config] = await Promise.all([listNights(), loadAgents(), loadHarnessConfig()]);
  const intro = <HomeIntro agents={agents} minutes={config.time_limit_minutes} nightCount={nights.length} />;

  if (nights.length === 0) {
    return (
      <>
        {intro}
        <section className="night-head">
          <h2 className="night-title">Nothing yet</h2>
          <p>The first night hasn’t happened yet. Check back tomorrow morning.</p>
        </section>
      </>
    );
  }

  const [latest, ...older] = nights;
  const entries = await getNight(latest);
  const olderNights = await Promise.all(older.map(async (date) => ({ date, entries: await getNight(date) })));

  return (
    <>
      {intro}

      <NightHeader id="latest" date={latest} number={nights.length} entries={entries} label="The latest night" as="h2" />

      {entries.map((entry) => (
        <EntryLetter key={entry.agent} entry={entry} preview />
      ))}

      <p className="night-permalink">
        <Link href={`/night/${latest}`}>This night on its own page →</Link>
      </p>

      {olderNights.length > 0 && (
        <section className="archive" aria-labelledby="earlier">
          <h2 id="earlier" className="section-title">
            Earlier nights
          </h2>
          <ol className="archive-list">
            {olderNights.map((night, i) => (
              <li key={night.date} className="archive-night">
                <p className="eyebrow">Night {older.length - i}</p>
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
    </>
  );
}
