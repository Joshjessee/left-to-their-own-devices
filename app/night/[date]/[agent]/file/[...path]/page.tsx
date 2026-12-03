// Shows one file an AI left in its workspace, as plain text with line
// numbers. Files are only ever displayed, never run.

import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { getEntry, getFile, getNight, listNights } from "@/lib/entries";
import { formatBytes, formatDate } from "@/lib/format";

const MAX_LINES = 5000;

export async function generateStaticParams() {
  const params: { date: string; agent: string; path: string[] }[] = [];
  for (const date of await listNights()) {
    for (const entry of await getNight(date)) {
      for (const f of entry.files) params.push({ date, agent: entry.agent, path: f.path.split("/") });
    }
  }
  return params.length ? params : [{ date: "none", agent: "none", path: ["none"] }];
}

async function load(date: string, agent: string, segments: string[]) {
  // Values usually arrive as written; if not, try them URL-decoded.
  const found = await getFile(date, agent, segments);
  if (found) return found;
  try {
    return await getFile(date, agent, segments.map(decodeURIComponent));
  } catch {
    return null;
  }
}

export async function generateMetadata({
  params,
}: PageProps<"/night/[date]/[agent]/file/[...path]">): Promise<Metadata> {
  const { date, agent, path } = await params;
  const file = await load(date, agent, path);
  return { title: file ? file.info.path : "Not found" };
}

export default async function FilePage({ params }: PageProps<"/night/[date]/[agent]/file/[...path]">) {
  const { date, agent, path } = await params;
  const [file, entry] = await Promise.all([load(date, agent, path), getEntry(date, agent)]);
  if (!file || !entry) notFound();

  const lines = file.text?.split("\n") ?? [];
  if (lines.length > 1 && lines[lines.length - 1] === "") lines.pop();

  return (
    <div className="details">
      <p className="crumbs">
        <Link href={`/night/${date}/${agent}#files`}>
          ← Behind the scenes: {entry.displayName}, {formatDate(date)}
        </Link>
      </p>
      <h1 className="file-heading">
        <code>{file.info.path}</code>
      </h1>
      <p className="small muted">
        {formatBytes(file.info.size)}
        {file.text !== null && ` · ${lines.length} line${lines.length === 1 ? "" : "s"}`} · left in the workspace by{" "}
        {entry.displayName}. Shown as plain text; nothing here is run.
      </p>

      {file.text === null ? (
        <p className="notice">
          {file.reason === "binary"
            ? "This isn't a text file, so it can't be shown here."
            : "This file is too large to show here."}
        </p>
      ) : (
        <>
          <pre className="code">
            <code>
              {lines.slice(0, MAX_LINES).map((line, i) => (
                <span className="code-line" key={i}>
                  {line}
                  {"\n"}
                </span>
              ))}
            </code>
          </pre>
          {lines.length > MAX_LINES && (
            <p className="harness-note">Showing the first {MAX_LINES} of {lines.length} lines.</p>
          )}
        </>
      )}
    </div>
  );
}
