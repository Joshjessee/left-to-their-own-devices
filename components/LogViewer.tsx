// Readable session log: the AI's messages in order, with tool use folded
// away (click to open) and the raw JSON of every line one click away.

import type { LogEvent, LogLine } from "@/lib/log";

const MAX_TEXT = 4000;
const MAX_RAW = 20000;

function Clipped({ text, max = MAX_TEXT }: { text: string; max?: number }) {
  if (text.length <= max) return <>{text}</>;
  return (
    <>
      {text.slice(0, max)}
      <span className="log-clipped">
        {"\n"}… {text.length - max} more characters in the raw log
      </span>
    </>
  );
}

function firstLine(s: string): string {
  const line = s.split("\n").find((l) => l.trim()) ?? "";
  return line.length > 100 ? line.slice(0, 99) + "…" : line;
}

function Event({ ev, agentName }: { ev: LogEvent; agentName: string }) {
  switch (ev.kind) {
    case "start":
    case "end":
      return <p className="log-marker">{ev.text}</p>;
    case "prompt":
      return (
        <details className="log-fold log-prompt">
          <summary>The nightly prompt</summary>
          <pre>
            <Clipped text={ev.text} />
          </pre>
        </details>
      );
    case "say":
      return (
        <div className="log-say">
          <span className="log-who">{agentName}</span>
          <p>
            <Clipped text={ev.text} max={20000} />
          </p>
        </div>
      );
    case "think":
      return (
        <details className="log-fold log-think">
          <summary>Thinking</summary>
          <pre>
            <Clipped text={ev.text} />
          </pre>
        </details>
      );
    case "tool":
      return (
        <details className="log-fold log-tool">
          <summary>
            Used <code>{ev.name}</code>
            {ev.summary && <span className="log-summary"> {ev.summary}</span>}
          </summary>
          <pre>
            <Clipped text={ev.detail} />
          </pre>
        </details>
      );
    case "tool_result":
      return (
        <details className={`log-fold log-result${ev.isError ? " is-error" : ""}`}>
          <summary>
            {ev.isError ? "Error" : "Result"}
            {ev.text.trim() && <span className="log-summary"> {firstLine(ev.text)}</span>}
          </summary>
          <pre>
            <Clipped text={ev.text || "(empty)"} />
          </pre>
        </details>
      );
    case "error":
      return <p className="log-error">{ev.text}</p>;
    case "other":
      return <p className="log-other">{ev.text}</p>;
  }
}

export function LogViewer({
  lines,
  total,
  agentName,
  rawUrl,
}: {
  lines: LogLine[];
  total: number;
  agentName: string;
  rawUrl: string | null;
}) {
  // Raw lines shown; can be more than lines.length when streamed pieces were joined.
  const lastLine = lines.at(-1);
  const shown = lastLine ? (lastLine.last ?? lastLine.n) : 0;
  return (
    <div className="log">
      {lines.map((line) => (
        <div className="log-line" key={line.n}>
          <div className="log-events">
            {line.events.map((ev, i) => (
              <Event key={i} ev={ev} agentName={agentName} />
            ))}
          </div>
          <details className="log-raw">
            <summary aria-label={line.last ? `Raw JSON for lines ${line.n} to ${line.last}` : `Raw JSON for line ${line.n}`}>
              {"{ }"}
            </summary>
            <pre>
              <Clipped text={line.raw} max={MAX_RAW} />
            </pre>
          </details>
        </div>
      ))}
      {total > shown && (
        <p className="harness-note">
          Showing the first {shown} of {total} lines.{" "}
          {rawUrl && <a href={rawUrl}>The full raw log</a>} has everything.
        </p>
      )}
    </div>
  );
}
