// A night's build page: what an AI made that night, to try out or look at
// closely. Web pages it built run here only when a visitor presses Start,
// sealed off from the rest of the site (components/BuildPlayer.tsx).
// Pictures it made are shown large, and drawn ones can be replayed shape by
// shape (components/PictureReplay.tsx). If an AI's page stops with an error as
// it opens and the site has a fix for it (lib/repairs.ts), the player runs
// the site's fixed copy and says so.

import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { BuildPlayer, type PlayerPage } from "@/components/BuildPlayer";
import { PictureReplay } from "@/components/PictureReplay";
import { buildLinkLabel, isDrawing } from "@/lib/builds";
import { getEntry, getNight, listNights } from "@/lib/entries";
import { formatDate } from "@/lib/format";
import { fileViewerUrl, mediaUrl, playUrl } from "@/lib/paths";
import { repairedPath } from "@/lib/repairs";
import { pageMetadata } from "@/lib/site";

export async function generateStaticParams() {
  const params: { date: string; agent: string }[] = [];
  for (const date of await listNights()) {
    for (const entry of await getNight(date)) {
      if (buildLinkLabel(entry.build)) params.push({ date, agent: entry.agent });
    }
  }
  return params.length ? params : [{ date: "none", agent: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/night/[date]/[agent]/build">): Promise<Metadata> {
  const { date, agent } = await params;
  const entry = await getEntry(date, agent);
  if (!entry || !buildLinkLabel(entry.build)) return { title: "Not found" };
  const name = entry.displayName;
  const hasPages = entry.build.pages.length > 0;
  return pageMetadata(
    hasPages ? `Try ${name}’s build, ${formatDate(date)}` : `${name}’s pictures, ${formatDate(date)}`,
    hasPages
      ? `Try out what ${name} built on the night of ${formatDate(date)}${entry.parsed?.title ? `: ${entry.parsed.title}` : ""}.`
      : `The pictures ${name} made on the night of ${formatDate(date)}, up close.`,
  );
}

export default async function BuildPage({ params }: PageProps<"/night/[date]/[agent]/build">) {
  const { date, agent } = await params;
  const entry = await getEntry(date, agent);
  if (!entry || !buildLinkLabel(entry.build)) notFound();

  const name = entry.displayName;
  const { pages, otherPages, newImages, olderImages } = entry.build;
  const playerPages: PlayerPage[] = [
    ...pages.map((p) => ({ ...p, tonight: true })),
    ...otherPages.map((p) => ({ ...p, tonight: false })),
  ].map((p) => ({
    ...p,
    url: playUrl(date, agent, p.path),
    codeUrl: fileViewerUrl(date, agent, p.path),
    repairedUrl: p.repairs.length > 0 ? playUrl(date, agent, repairedPath(p.path)) : null,
  }));
  // Pages the site had to fix so they run (lib/repairs.ts).
  const fixedCount = pages.filter((p) => p.repairs.length > 0).length;
  // Pages the harness failed to save that night, rebuilt from the session log.
  const rebuilt = pages.filter((p) => entry.meta.rebuilt_files?.includes(p.path)).map((p) => p.path);

  return (
    <div className="details build">
      <p className="crumbs">
        <Link href={`/night/${date}#${agent}`}>← Back to the night of {formatDate(date)}</Link>
      </p>

      <p className="eyebrow">The build</p>
      <h1 className="details-heading">
        {name}, {formatDate(date)}
      </h1>
      {entry.parsed?.title && <p className="details-title">{entry.parsed.title}</p>}

      {pages.length > 0 && (
        <section aria-labelledby="try">
          <h2 id="try">Try it</h2>
          <p className="harness-note">
            {pages.length === 1
              ? `This is the web page ${name} built or changed that night.`
              : `These are the web pages ${name} built or changed that night.`}{" "}
            {rebuilt.length > 0 &&
              `Our system failed to save ${rebuilt.join(", ")} that night, so we rebuilt it later from the changes recorded in ${name}’s session log. `}
            {fixedCount === 0
              ? rebuilt.length > 0
                ? ""
                : pages.length === 1
                  ? `It’s exactly as ${name} left it.`
                  : `They’re exactly as ${name} left them.`
              : pages.length === 1
                ? "The site made a small fix so it runs, explained just below."
                : `The site made a small fix to ${fixedCount === 1 ? "one of them" : "some of them"} so ${
                    fixedCount === 1 ? "it runs" : "they run"
                  }, explained with ${fixedCount === 1 ? "it" : "each"}.`}{" "}
            Press Start to run it. It runs sealed off: it can’t reach the rest of this site or anywhere else on the
            internet, and nothing you do in it is kept.
          </p>
          <BuildPlayer agentName={name} pages={playerPages} />
        </section>
      )}

      {newImages.length > 0 && (
        <section aria-labelledby="pictures">
          <h2 id="pictures">{newImages.length === 1 ? "The picture it made" : "The pictures it made"}</h2>
          <p className="small muted">
            Made or changed that night. Click {newImages.length === 1 ? "it" : "one"} to see it full size.
            {newImages.some(isDrawing) &&
              (newImages.length === 1
                ? " It can also be replayed shape by shape."
                : " Drawn pictures can also be replayed shape by shape.")}
          </p>
          {newImages.map((img) => {
            const src = mediaUrl(date, agent, "images", img);
            return (
              <PictureReplay
                key={img}
                src={src}
                canReplay={isDrawing(img)}
                name={img}
                alt={`A picture ${name} made: ${img}`}
                agentName={name}
              />
            );
          })}
        </section>
      )}

      {olderImages.length > 0 && (
        <details className="older-pictures">
          <summary>
            {olderImages.length} {olderImages.length === 1 ? "picture" : "pictures"} from earlier nights, still in{" "}
            {name}’s workspace
          </summary>
          <div className="gallery">
            {olderImages.map((img) => (
              <a key={img} href={mediaUrl(date, agent, "images", img)}>
                <img
                  src={mediaUrl(date, agent, "images", img)}
                  alt={`A picture ${name} made on an earlier night: ${img}`}
                  loading="lazy"
                  decoding="async"
                />
              </a>
            ))}
          </div>
        </details>
      )}

      <p className="build-foot">
        <Link href={`/night/${date}#${agent}`}>Read what {name} wrote about it →</Link>
        <Link href={`/night/${date}/${agent}`}>Behind the scenes →</Link>
      </p>
    </div>
  );
}
