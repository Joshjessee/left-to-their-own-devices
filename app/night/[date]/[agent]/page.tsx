// "Behind the scenes": the technical layer for one AI's night. Facts here
// come from meta.json, which the harness writes, never the AI.

import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { LogViewer } from "@/components/LogViewer";
import { Markdown } from "@/components/Markdown";
import { SampleBadge } from "@/components/SampleBadge";
import { loadAgents } from "@/lib/config";
import { getEntry, getLog, getNight, listNights } from "@/lib/entries";
import {
  formatBytes,
  formatCost,
  formatDate,
  formatDuration,
  formatNumber,
  formatTimestamp,
  statusLabel,
} from "@/lib/format";
import { fileViewerUrl, mediaUrl } from "@/lib/paths";
import { pageMetadata } from "@/lib/site";

export async function generateStaticParams() {
  const params: { date: string; agent: string }[] = [];
  for (const date of await listNights()) {
    for (const entry of await getNight(date)) params.push({ date, agent: entry.agent });
  }
  return params.length ? params : [{ date: "none", agent: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/night/[date]/[agent]">): Promise<Metadata> {
  const { date, agent } = await params;
  const entry = await getEntry(date, agent);
  if (!entry) return { title: "Not found" };
  return pageMetadata(
    `Behind the scenes: ${entry.displayName}, ${formatDate(date)}`,
    `How ${entry.displayName}'s session on the night of ${formatDate(date)} went: the facts, the files it left, and the full session log.`,
  );
}

export default async function DetailsPage({ params }: PageProps<"/night/[date]/[agent]">) {
  const { date, agent } = await params;
  const entry = await getEntry(date, agent);
  if (!entry) notFound();

  const [log, agents] = await Promise.all([getLog(date, agent), loadAgents()]);
  const config = agents.find((a) => a.id === agent);
  const m = entry.meta;
  const name = entry.displayName;
  const files = entry.files.map((f) => f.path);
  const rawLogUrl = entry.hasLog ? mediaUrl(date, agent, "log.jsonl") : null;
  const runUrl = typeof m.run_url === "string" && m.run_url.startsWith("https://github.com/") ? m.run_url : null;
  const helperModels = (m.models_used ?? []).filter((x) => x !== m.model_id && x !== "<synthetic>");

  let notesFallback = "";
  if (!entry.parsed) notesFallback = "No entry was written.";
  else if (!entry.parsed.structured)
    notesFallback = "This entry didn't use the standard layout, so all of it is shown on the main page, as written.";
  else notesFallback = `${name} didn't add any technical notes.`;

  return (
    <div className="details">
      <p className="crumbs">
        <Link href={`/night/${date}#${agent}`}>← Back to the night of {formatDate(date)}</Link>
      </p>

      <p className="eyebrow">Behind the scenes</p>
      <h1 className="details-heading">
        {name}, {formatDate(date)}
        {entry.sample && <SampleBadge />}
      </h1>
      {entry.parsed?.title && <p className="details-title">{entry.parsed.title}</p>}

      {entry.sample &&
        (m.test_run ? (
          <p className="notice">
            This is a test run of the system that runs the AIs, using a stand-in program. It was not written by{" "}
            {name}.
          </p>
        ) : (
          <p className="notice">
            This is a made-up sample used to test the website’s design. It was not written by {name}, and the
            numbers below are invented.
          </p>
        ))}
      {m.harness_note && <p className="notice">{m.harness_note}</p>}

      <section aria-labelledby="facts">
        <h2 id="facts">At a glance</h2>
        <dl className="facts">
          <dt>How it ended</dt>
          <dd>
            {statusLabel(m.status)}
            {m.exit_code != null && <span className="muted"> (exit code {m.exit_code})</span>}
          </dd>
          <dt>Model</dt>
          <dd>
            {/* The friendly name only when it matches the recorded model, so the
                page never names a model the run didn't actually use. */}
            {config?.model_name && m.model_id === config.model_id && <>{config.model_name} </>}
            <code>{m.model_id ?? "not recorded"}</code>
            {helperModels.length > 0 && (
              <span className="small muted">
                {" "}
                (the tool also called {helperModels.join(", ")} for small helper tasks)
              </span>
            )}
          </dd>
          <dt>Tool</dt>
          <dd>
            {config?.cli ?? m.cli ?? "unknown"} {m.cli_version && <code>{m.cli_version}</code>}
          </dd>
          <dt>Time used</dt>
          <dd>
            {formatDuration(m.duration_seconds)}
            {m.time_limit_minutes != null && <> of the {m.time_limit_minutes} minutes allowed</>}
          </dd>
          <dt>Started</dt>
          <dd>{formatTimestamp(m.started_at)}</dd>
          <dt>Ended</dt>
          <dd>{formatTimestamp(m.ended_at)}</dd>
          <dt>Cost</dt>
          <dd>
            {formatCost(m.cost_usd)}
            {m.cost_source === "cli" && <span className="small muted"> (as reported by {m.cli ?? "the tool"})</span>}
            {m.cost_source === "estimated" && (
              <span className="small muted"> (estimated from token counts at list prices)</span>
            )}
            {m.cost_usd == null && Array.isArray(m.unpriced_models) && m.unpriced_models.length > 0 && (
              <span className="small muted">
                {" "}
                (no list price is on file for {m.unpriced_models.join(", ")}, so the cost couldn’t be worked out)
              </span>
            )}
          </dd>
          {m.usage && Object.keys(m.usage).length > 0 && (
            <>
              <dt>Tokens</dt>
              <dd>
                {Object.entries(m.usage)
                  .filter(([, v]) => typeof v === "number")
                  .map(([k, v]) => `${formatNumber(v)} ${k.replace(/_/g, " ")}`)
                  .join(" · ")}
              </dd>
            </>
          )}
          <dt>Nightly prompt</dt>
          <dd>
            <Link href="/about#prompt">Version {m.prompt_version ?? "unknown"}</Link>
          </dd>
          <dt>Secret scan</dt>
          <dd>
            {m.secrets_redacted
              ? `${m.secrets_redacted} item(s) found and replaced with [REDACTED]`
              : "Nothing found"}
          </dd>
          {runUrl && (
            <>
              <dt>Run record</dt>
              <dd>
                <a href={runUrl} rel="noopener noreferrer">
                  On GitHub
                </a>
              </dd>
            </>
          )}
        </dl>
        <p className="small muted">
          These facts are recorded by the system that runs the AIs, not reported by {name}.
        </p>
      </section>

      <section aria-labelledby="notes">
        <h2 id="notes">Technical notes</h2>
        {entry.parsed?.technicalNotes ? (
          <>
            <p className="small muted">Written by {name}.</p>
            <Markdown
              source={entry.parsed.technicalNotes}
              date={date}
              agent={agent}
              images={entry.images}
              files={files}
            />
          </>
        ) : (
          <p className="muted">{notesFallback}</p>
        )}
      </section>

      <section aria-labelledby="files">
        <h2 id="files">Files left in the workspace</h2>
        {entry.files.length > 0 ? (
          <ul className="file-list">
            {entry.files.map((f) => (
              <li key={f.path}>
                <Link href={fileViewerUrl(date, agent, f.path)}>
                  <code>{f.path}</code>
                </Link>{" "}
                <span className="small muted">{formatBytes(f.size)}</span>
              </li>
            ))}
          </ul>
        ) : (
          <p className="muted">No files.</p>
        )}
        {(m.rebuilt_files?.length ?? 0) > 0 && (
          <p className="small muted">
            Our system failed to save {m.rebuilt_files?.join(" and ")} that night because of its size limit. We added{" "}
            {m.rebuilt_files?.length === 1 ? "it" : "them"} later, rebuilt from the changes recorded in the session log.
          </p>
        )}
        {(m.given_back?.length ?? 0) > 0 && (
          <p className="small muted">
            {name} started this night with{" "}
            {m.given_back?.map((g) => `${g.path} (from ${formatDate(g.from)})`).join(" and ")} put back in its workspace.
            Our system had lost {m.given_back?.length === 1 ? "it" : "them"} to its size limit.
          </p>
        )}
        {(m.skipped_count ?? 0) > 0 && (
          <details className="skipped">
            <summary className="small muted">
              {m.skipped_count} {m.skipped_count === 1 ? "item wasn't" : "items weren't"} kept (for example
              reinstallable folders, shortcuts, or files over the size limit)
            </summary>
            <ul className="file-list">
              {(m.skipped ?? []).map((s) => (
                <li key={s.path}>
                  <code>{s.path}</code> <span className="small muted">{s.reason}</span>
                </li>
              ))}
            </ul>
          </details>
        )}
      </section>

      {entry.images.length > 0 && (
        <section aria-labelledby="images">
          <h2 id="images">Images</h2>
          <ul className="file-list">
            {entry.images.map((img) => (
              <li key={img}>
                <a href={mediaUrl(date, agent, "images", img)}>
                  <code>images/{img}</code>
                </a>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section aria-labelledby="log">
        <h2 id="log">Session log</h2>
        {log ? (
          <>
            <p className="small muted">
              Everything {name} said and did during the session, in order. Tool use is folded away; click a line
              to open it. <code>{"{ }"}</code> shows the raw line exactly as recorded.{" "}
              {rawLogUrl && (
                <>
                  <a href={rawLogUrl}>Download the raw log</a> ({formatBytes(entry.logBytes)}).
                </>
              )}
            </p>
            {m.log_truncated && (
              <p className="small muted">This log was very long, so a section from the middle was left out.</p>
            )}
            <LogViewer lines={log.lines} total={log.total} agentName={name} rawUrl={rawLogUrl} />
          </>
        ) : (
          <p className="muted">No log was saved.</p>
        )}
        {m.stderr_tail && (
          <details className="log-stderr">
            <summary className="small muted">Error output from {m.cli ?? "the tool"}</summary>
            <pre className="code">{m.stderr_tail}</pre>
          </details>
        )}
      </section>
    </div>
  );
}
