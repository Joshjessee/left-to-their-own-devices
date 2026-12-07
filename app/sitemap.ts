// sitemap.xml: a list of every page, so search engines can find them all.
// Built along with the rest of the site, so it's up to date after each merge.

import type { MetadataRoute } from "next";
import { loadAgents } from "@/lib/config";
import { getNight, listNights } from "@/lib/entries";
import { SITE_URL } from "@/lib/site";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const [nights, agents] = await Promise.all([listNights(), loadAgents()]);
  const url = (path: string) => new URL(path, SITE_URL).toString();
  const latest = nights[0];

  const pages: MetadataRoute.Sitemap = [
    { url: url("/"), lastModified: latest, changeFrequency: "daily", priority: 1 },
    { url: url("/about"), changeFrequency: "monthly", priority: 0.7 },
    ...agents.map((a) => ({ url: url(`/agent/${a.id}`), lastModified: latest, changeFrequency: "daily" as const, priority: 0.7 })),
  ];

  for (const date of nights) {
    pages.push({ url: url(`/night/${date}`), lastModified: date, priority: 0.8 });
    for (const entry of await getNight(date)) {
      pages.push({ url: url(`/night/${date}/${entry.agent}`), lastModified: date, priority: 0.4 });
    }
  }
  return pages;
}
