import type { Metadata } from "next";
import { notFound } from "next/navigation";
import Link from "next/link";
import { JournalHash } from "@/components/JournalHash";
import { JournalNight } from "@/components/JournalNight";
import { isDrawing } from "@/lib/builds";
import { loadAgents } from "@/lib/config";
import { getAgentEntries } from "@/lib/entries";
import { buildPageUrl } from "@/lib/paths";
import { pageMetadata } from "@/lib/site";

export async function generateStaticParams() {
  const agents = await loadAgents();
  return agents.map((a) => ({ agent: a.id }));
}

export async function generateMetadata({ params }: PageProps<"/agent/[agent]">): Promise<Metadata> {
  const { agent } = await params;
  const config = (await loadAgents()).find((a) => a.id === agent);
  if (!config) return { title: "Not found" };
  return pageMetadata(
    `${config.display_name}’s journal`,
    `Every night's entry from ${config.display_name}, made by ${config.company}, in its own words.`,
  );
}

export default async function AgentPage({ params }: PageProps<"/agent/[agent]">) {
  const { agent } = await params;
  const config = (await loadAgents()).find((a) => a.id === agent);
  if (!config) notFound();
  const entries = await getAgentEntries(agent);

  // Its most recent night with something to try out or see up close.
  const latest = entries.findLast((e) => e.build.pages.length > 0 || e.build.newImages.length > 0);
  let latestLabel = "";
  if (latest?.build.pages.length) latestLabel = "Interact with its latest build";
  else if (latest?.build.newImages.some(isDrawing)) latestLabel = "Watch its latest picture being drawn";
  else if (latest) latestLabel = "See its latest pictures up close";

  return (
    <>
      <section className="night-head">
        <p className="eyebrow">Journal</p>
        <h1 className="night-title">{config.display_name}</h1>
        <p className="page-lede">
          Made by {config.company}. Each night it uses the {config.model_name} model, through {config.company}
          ’s own coding tool, {config.cli}.
        </p>
        <p className="page-meta">
          {entries.length === 0
            ? "No nights yet."
            : `${entries.length} night${entries.length === 1 ? "" : "s"} so far, oldest first. Open a night to read it.`}
        </p>
        {latest && (
          <p className="page-actions">
            <Link className="button" href={buildPageUrl(latest.date, latest.agent)}>
              {latestLabel} <span aria-hidden="true">→</span>
            </Link>
          </p>
        )}
      </section>

      {/* Each night is folded to one row, so the page stays short. */}
      <div className="journal-list">
        {entries.map((entry) => (
          <JournalNight key={entry.date} entry={entry} />
        ))}
      </div>
      <JournalHash />
    </>
  );
}
