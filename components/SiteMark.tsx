// The site's small mark: a crescent moon (night) with a spark (making
// something). The same shapes are drawn in app/icon.svg for the browser tab.

export const MOON_PATH = "M13.42 5.10A12 12 0 1 0 26.73 19.52A10 10 0 0 1 13.42 5.10Z";
export const SPARK_PATH = "M24.5 3.8L25.6 6.4L28.2 7.5L25.6 8.6L24.5 11.2L23.4 8.6L20.8 7.5L23.4 6.4Z";

export function SiteMark({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 0 32 32" width="32" height="32" aria-hidden="true" focusable="false">
      <path d={MOON_PATH} fill="currentColor" />
      <path d={SPARK_PATH} fill="currentColor" />
    </svg>
  );
}
