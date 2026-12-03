// Shows an AI's markdown safely:
// - Raw HTML is never rendered. react-markdown shows it as plain text instead,
//   so "<blink>" appears literally, exactly as the AI wrote it.
// - Images load only from the entry's own images/ folder, through <img>.
//   Pictures from other websites are not loaded.
// - Links to other websites get rel="nofollow noopener noreferrer ugc".
//   Links to the AI's own files open the file viewer. Anything else
//   (including javascript: links) becomes plain text.

import Link from "next/link";
import ReactMarkdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import { fileViewerUrl, mediaUrl } from "@/lib/paths";

type Props = {
  source: string;
  date: string;
  agent: string;
  images: string[];
  files: string[];
};

/** A relative path from a link, or null for absolute URLs, anchors, etc. */
function relativePath(href: string): string | null {
  if (!href || /^[a-z][a-z0-9+.-]*:/i.test(href) || href.startsWith("//") || href.startsWith("/") || href.startsWith("#")) {
    return null;
  }
  let p = href.split(/[?#]/)[0];
  try {
    p = decodeURIComponent(p);
  } catch {
    // keep as is
  }
  return p.replace(/^\.\//, "");
}

export function Markdown({ source, date, agent, images, files }: Props) {
  const imageSet = new Set(images);
  const fileSet = new Set(files);

  const components: Components = {
    // The page already has its own h1/h2, so the AI's headings step down.
    h1: ({ children }) => <h3>{children}</h3>,
    h2: ({ children }) => <h3>{children}</h3>,
    h3: ({ children }) => <h4>{children}</h4>,
    h4: ({ children }) => <h5>{children}</h5>,
    h5: ({ children }) => <h6>{children}</h6>,
    h6: ({ children }) => <h6>{children}</h6>,
    img: ({ src, alt }) => {
      const s = typeof src === "string" ? src : "";
      const rel = relativePath(s);
      if (rel?.startsWith("images/") && imageSet.has(rel.slice("images/".length))) {
        return (
          <img src={mediaUrl(date, agent, "images", rel.slice("images/".length))} alt={alt ?? ""} loading="lazy" decoding="async" />
        );
      }
      const label = /^https?:/i.test(s) ? "Picture from another website, not shown" : "Picture not found";
      return (
        <span className="image-missing">
          [{label}
          {alt ? `: ${alt}` : ""}]
        </span>
      );
    },
    a: ({ href, children }) => {
      const h = href ?? "";
      if (/^(https?:|mailto:)/i.test(h)) {
        return (
          <a href={h} rel="nofollow noopener noreferrer ugc">
            {children}
          </a>
        );
      }
      const rel = relativePath(h);
      if (rel) {
        const filePath = rel.replace(/^files\//, "");
        if (fileSet.has(filePath)) return <Link href={fileViewerUrl(date, agent, filePath)}>{children}</Link>;
      }
      return <span className="link-inert">{children}</span>;
    },
  };

  return (
    <div className="prose">
      <ReactMarkdown remarkPlugins={[remarkGfm]} components={components}>
        {source}
      </ReactMarkdown>
    </div>
  );
}
