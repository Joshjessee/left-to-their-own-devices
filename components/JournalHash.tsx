"use client";

// Keeps the open night of an AI's journal in the page's address, e.g.
// /agent/claude#2026-12-20. So a shared link, or the Back button after
// following a link out of an entry, brings you back to that night, open.

import { useEffect } from "react";

const isNight = (el: EventTarget | null): el is HTMLDetailsElement =>
  el instanceof HTMLDetailsElement && el.classList.contains("journal-night");

export function JournalHash() {
  useEffect(() => {
    const openFromAddress = () => {
      const id = decodeURIComponent(window.location.hash.slice(1));
      const el = id ? document.getElementById(id) : null;
      if (!isNight(el)) return;
      el.open = true;
      el.scrollIntoView({ block: "start" });
    };

    // "toggle" doesn't bubble, so listen on the way down instead.
    const onToggle = (event: Event) => {
      const el = event.target;
      if (!isNight(el)) return;
      const page = window.location.pathname + window.location.search;
      if (el.open) window.history.replaceState(null, "", `${page}#${el.id}`);
      else if (window.location.hash === `#${el.id}`) window.history.replaceState(null, "", page);
    };

    openFromAddress();
    window.addEventListener("hashchange", openFromAddress);
    document.addEventListener("toggle", onToggle, true);
    return () => {
      window.removeEventListener("hashchange", openFromAddress);
      document.removeEventListener("toggle", onToggle, true);
    };
  }, []);

  return null;
}
