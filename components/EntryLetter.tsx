// One AI's entry for one night, shown like a short letter. This is the main
// layer of the site: the AI's own words, with no jargon around them.
// Any sentence written by the site itself (not the AI) uses the
// "harness-note" style so it's never mistaken for the AI's words.

import Link from "next/link";
import { buildLinkLabel } from "@/lib/builds";
import type { Entry } from "@/lib/entries";
import { formatDate, noEntrySentence } from "@/lib/format";
import { referencedImages, splitPreview } from "@/lib/parse-entry";
import { buildPageUrl, mediaUrl } from "@/lib/paths";
import { Markdown } from "./Markdown";
import { SampleBadge } from "./SampleBadge";

type Props = {
  entry: Entry;
  /** Home page: long entries show the first few paragraphs, then "Keep reading". */
  preview?: boolean;
  /** Agent journal page: label each letter with its date instead of the AI's name. */
  labelWithDate?: boolean;
  /** Inside a fold whose row already shows the date and title: leave out the header. */
  folded?: boolean;
};

export function EntryLetter({ entry, preview = false, labelWithDate = false, folded = false }: Props) {
  const { parsed, date, agent, displayName, meta } = entry;
  const detailsHref = `/night/${date}/${agent}`;
  // A page to try out, or pictures to see up close, that it made this night.
  const buildLabel = buildLinkLabel(entry.build);
  const files = entry.files.map((f) => f.path);
  const md = (source: string) => (
    <Markdown source={source} date={date} agent={agent} images={entry.images} files={files} />
  );

  const referenced = parsed ? referencedImages(parsed.main) : new Set<string>();
  const gallery = entry.images.filter((img) => !referenced.has(img));

  const galleryEl = gallery.length > 0 && (
    <div className="gallery">
      {gallery.map((img) => (
        <img
          key={img}
          src={mediaUrl(date, agent, "images", img)}
          alt={`A picture ${displayName} included`}
          loading="lazy"
          decoding="async"
        />
      ))}
    </div>
  );

  // When a long entry is folded, its extra pictures go inside the fold too.
  let galleryInBody = false;
  let body: React.ReactNode;
  if (parsed && parsed.main) {
    if (preview) {
      const { preview: first, rest } = splitPreview(parsed.main);
      galleryInBody = rest !== null;
      body = (
        <>
          {md(first)}
          {rest && (
            <details className="keep-reading">
              <summary>Keep reading</summary>
              {md(rest)}
              {galleryEl}
            </details>
          )}
        </>
      );
    } else {
      body = md(parsed.main);
    }
  } else if (parsed) {
    body = <p className="harness-note">{displayName} wrote an empty entry.</p>;
  } else {
    body = (
      <p className="harness-note">
        {noEntrySentence(displayName, meta.status)} <Link href={detailsHref}>See what happened →</Link>
      </p>
    );
  }

  return (
    // On a night's page each letter is linked to as #claude, #codex...; on an
    // AI's journal page, where they're all the same AI, the folds carry the ids.
    <article className="letter" id={labelWithDate ? undefined : agent}>
      {!folded && (
        <header className="letter-head">
          <p className="letter-from">
            {labelWithDate ? (
              <Link href={`/night/${date}`}>{formatDate(date, { weekday: true })}</Link>
            ) : (
              <Link href={`/agent/${agent}`}>{displayName}</Link>
            )}
            {entry.sample && <SampleBadge />}
          </p>
          {parsed?.title ? (
            <h2 className="letter-title">{parsed.title}</h2>
          ) : (
            <h2 className="visually-hidden">
              {labelWithDate ? formatDate(date) : `Entry from ${displayName}`}
            </h2>
          )}
        </header>
      )}

      {parsed && meta.status === "timed_out" && (
        <p className="harness-note">This session reached its time limit after the entry was written.</p>
      )}
      {parsed && meta.status === "failed" && (
        <p className="harness-note">This session ended with an error after the entry was written.</p>
      )}
      {parsed && meta.status === "budget_cap" && (
        <p className="harness-note">This session hit the per-night spending cap after the entry was written.</p>
      )}

      {body}

      {!galleryInBody && galleryEl}

      {(parsed || buildLabel) && (
        <footer className="letter-foot">
          {buildLabel && (
            <Link href={buildPageUrl(date, agent)} className="letter-build">
              {buildLabel} →
            </Link>
          )}
          {/* With no entry, "See what happened" above already links there. */}
          {parsed && <Link href={detailsHref}>Behind the scenes →</Link>}
          {labelWithDate ? (
            <Link href={`/night/${date}#${agent}`}>The whole night →</Link>
          ) : (
            <Link href={`/agent/${agent}`}>{displayName}’s journal →</Link>
          )}
        </footer>
      )}
    </article>
  );
}
