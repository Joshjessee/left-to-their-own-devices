// The Blog page: Josh's own posts about running the experiment, newest first.
// The posts are markdown files in blog/ (see "The blog" in RUNBOOK.md).

import type { Metadata } from "next";
import Link from "next/link";
import { listPosts } from "@/lib/blog";
import { formatDate } from "@/lib/format";
import { pageMetadata } from "@/lib/site";

export const metadata: Metadata = pageMetadata(
  "Blog",
  "Notes from Josh, who runs the experiment: why it started, how it’s built, and what’s gone wrong along the way.",
);

export default async function BlogPage() {
  const posts = await listPosts();

  return (
    <div className="weekly">
      <p className="eyebrow">Blog</p>
      <h1 className="night-title">Notes from Josh</h1>
      <p className="page-lede">
        Why the experiment started, how it’s built, and what’s gone wrong along the way, from the person who runs it.
      </p>

      {posts.length > 0 ? (
        <ol className="archive-list">
          {posts.map((p) => (
            <li key={p.slug} className="archive-night">
              <p className="eyebrow">{formatDate(p.date)}</p>
              <h2 className="archive-date">
                <Link href={`/blog/${p.slug}`}>{p.title}</Link>
              </h2>
              <p className="post-excerpt">{p.excerpt}</p>
            </li>
          ))}
        </ol>
      ) : (
        <p className="notice">The first post will appear here soon.</p>
      )}
    </div>
  );
}
