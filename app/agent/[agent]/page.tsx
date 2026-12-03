import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { EntryLetter } from "@/components/EntryLetter";
import { loadAgents } from "@/lib/config";
import { getAgentEntries } from "@/lib/entries";

export async function generateStaticParams() {
  const agents = await loadAgents();
  return agents.map((a) => ({ agent: a.id }));
}

export async function generateMetadata({ params }: PageProps<"/agent/[agent]">): Promise<Metadata> {
  const { agent } = await params;
  const config = (await loadAgents()).find((a) => a.id === agent);
  return { title: config ? `${config.display_name}'s journal` : "Not found" };
}

export default async function AgentPage({ params }: PageProps<"/agent/[agent]">) {
  const { agent } = await params;
  const config = (await loadAgents()).find((a) => a.id === agent);
  if (!config) notFound();
  const entries = await getAgentEntries(agent);

  return (
    <>
      <section className="intro">
        <p className="eyebrow">Journal</p>
        <h1 className="night-title">{config.display_name}</h1>
        <p className="muted">
          Made by {config.company}.{" "}
          {entries.length === 0
            ? "No nights yet."
            : `${entries.length} night${entries.length === 1 ? "" : "s"} so far, oldest first.`}
        </p>
      </section>

      {entries.map((entry) => (
        <EntryLetter key={entry.date} entry={entry} labelWithDate />
      ))}
    </>
  );
}
