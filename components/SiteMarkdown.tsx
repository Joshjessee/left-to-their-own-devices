// Shows markdown written for the site itself, like the weekly rundowns in
// weeks/ and the blog posts in blog/. (The AIs' own writing goes through Markdown.tsx, which is stricter.)
// - Raw HTML is never rendered; it shows as plain text.
// - Links within the site ("/night/2026-12-04") work as normal site links.
//   Links to other websites get rel="noopener noreferrer". Anything else
//   (including javascript: links) becomes plain text.
// - Pictures load only from this site's own /media/ folder, where the build
//   copies the AIs' images, and /blog-images/, the blog's pictures. The site's security policy blocks other sites'
//   pictures anyway.

import Link from "next/link";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";

const components: Components = {
  // The page's title is the only h1, so "#" and "##" are both section headings.
  h1: ({ children }) => <h2>{children}</h2>,
  h2: ({ children }) => <h2>{children}</h2>,
  h3: ({ children }) => <h3>{children}</h3>,
  h4: ({ children }) => <h4>{children}</h4>,
  h5: ({ children }) => <h5>{children}</h5>,
  h6: ({ children }) => <h6>{children}</h6>,
  img: ({ src, alt }) => {
    const s = typeof src === "string" ? src : "";
    if ((s.startsWith("/media/") || s.startsWith("/blog-images/")) && !s.includes("..")) {
      return <img src={s} alt={alt ?? ""} loading="lazy" decoding="async" />;
    }
    return <span className="image-missing">[Picture not shown{alt ? `: ${alt}` : ""}]</span>;
  },
  a: ({ href, children }) => {
    const h = href ?? "";
    if (h.startsWith("/") && !h.startsWith("//")) return <Link href={h}>{children}</Link>;
    if (h.startsWith("#")) return <a href={h}>{children}</a>;
    if (/^(https?:|mailto:)/i.test(h)) {
      return (
        <a href={h} rel="noopener noreferrer">
          {children}
        </a>
      );
    }
    return <span className="link-inert">{children}</span>;
  },
};

export function SiteMarkdown({ source, className }: { source: string; className?: string }) {
  return (
    <div className={className ? `prose ${className}` : "prose"}>
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={components}>
        {source}
      </ReactMarkdown>
    </div>
  );
}
