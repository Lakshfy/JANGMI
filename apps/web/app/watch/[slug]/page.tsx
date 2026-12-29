import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import { getCatalogueConcept, catalogueConcepts } from "@/lib/catalogue";
import { PlaybackPreview } from "@/components/playback-preview";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return catalogueConcepts.map((title) => ({ slug: title.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const { slug } = await params;
  const title = getCatalogueConcept(slug);
  if (!title) return { title: "Title not found" };
  return {
    title: title.name,
    description: `${title.description} Explore the planned multilingual JANGMI Watch experience.`,
    robots: { index: false, follow: true },
  };
}

export default async function WatchTitlePage({ params }: Props) {
  const { slug } = await params;
  const title = getCatalogueConcept(slug);
  if (!title) notFound();

  return (
    <section className="title-detail-page section-wrap">
      <Link href="/watch" className="back-to-watch">← Back to discovery</Link>
      <div className="title-detail-hero">
        <div className={`title-detail-art ${title.tone}`}><span>{title.mark}</span><small>JANGMI TITLE CONCEPT</small></div>
        <div className="title-detail-copy">
          <p className="eyebrow">JANGMI WATCH / TITLE DETAILS</p>
          <h1>{title.name}</h1>
          <div className="title-detail-meta"><span>{title.type}</span><span>{title.year}</span><span>{title.duration}</span></div>
          <p>{title.synopsis}</p>
          <div className="title-detail-tags">{title.availableAudio.map((language) => <span key={language}>{language}</span>)}</div>
          <span className="status-label">CONCEPT ONLY · NOT AVAILABLE TO STREAM</span>
        </div>
      </div>
      <div className="playback-section-heading"><div><p className="eyebrow">THE JANGMI PLAYER</p><h2>Choose how you want to hear it.</h2></div><span>PLAYER PREVIEW</span></div>
      <PlaybackPreview title={title.name} languages={title.availableAudio} />
      <div className="title-rights-callout"><b>Why isn't this playable yet?</b><p>JANGMI is being built around properly licensed films and series. This title is fictional concept content used to demonstrate the product interface, not a real catalogue listing.</p></div>
    </section>
  );
}
