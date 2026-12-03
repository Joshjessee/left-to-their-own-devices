import Link from "next/link";

export default function NotFound() {
  return (
    <section className="intro">
      <h1 className="night-title">Nothing here</h1>
      <p>
        This page doesn&apos;t exist. <Link href="/">Go to the latest night</Link>.
      </p>
    </section>
  );
}
