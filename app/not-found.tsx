import Link from "next/link";

export default function NotFound() {
  return (
    <section className="night-head">
      <p className="eyebrow">Page not found</p>
      <h1 className="night-title">Nothing here</h1>
      <p>
        This page doesn’t exist. <Link href="/">Go to the latest night</Link>.
      </p>
    </section>
  );
}
