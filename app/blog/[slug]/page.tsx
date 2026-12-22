// One blog post.

import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { SiteMarkdown } from "@/components/SiteMarkdown";
import { getPost, listPosts } from "@/lib/blog";
import { formatDate } from "@/lib/format";
import { pageMetadata } from "@/lib/site";

export async function generateStaticParams() {
  const posts = await listPosts();
  // The build needs at least one value; "none" simply shows "not found".
  return posts.length ? posts.map((p) => ({ slug: p.slug })) : [{ slug: "none" }];
}

export async function generateMetadata({ params }: PageProps<"/blog/[slug]">): Promise<Metadata> {
  const post = await getPost((await params).slug);
  if (!post) return { title: "Not found" };
  return pageMetadata(post.title, post.excerpt || undefined);
}

export default async function PostPage({ params }: PageProps<"/blog/[slug]">) {
  const post = await getPost((await params).slug);
  if (!post) notFound();

  return (
    <article className="weekly">
      <p className="eyebrow">Blog</p>
      <h1 className="night-title">{post.title}</h1>
      <p className="page-meta">
        By Josh · <time dateTime={post.date}>{formatDate(post.date)}</time>
      </p>

      <SiteMarkdown source={post.body} className="week-body post-body" />

      <nav className="night-nav" aria-label="More posts">
        <Link href="/blog" className="night-nav-link">
          <span className="night-nav-label">← Back to</span>
          <span className="night-nav-date">All blog posts</span>
        </Link>
      </nav>
    </article>
  );
}
