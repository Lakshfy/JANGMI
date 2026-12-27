import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Studio",
  description: "JANGMI Studio is being developed for creators and rights holders to localize authorized video.",
  robots: { index: false, follow: true },
};

export default function StudioPage() {
  return (
    <section className="subpage section-wrap">
      <p className="eyebrow">JANGMI / 03</p>
      <h1>Make every story<br /><span>travel further.</span></h1>
      <p className="subpage-lede">JANGMI Studio is planned as a straightforward localization workspace for creators, studios and rights holders.</p>
      <div className="studio-layout">
        <div className="studio-preview"><div className="studio-preview-head"><span>JANGMI STUDIO</span><span>PROJECT PREVIEW</span></div><div className="waveform">{Array.from({ length: 46 }, (_, i) => <i key={i} style={{ height: `${16 + ((i * 19 + 13) % 58)}px` }} />)}</div><div className="studio-track"><span>ORIGINAL AUDIO</span><div /></div><div className="studio-track active-track"><span>HINDI DUB · CONCEPT</span><div /></div><div className="studio-foot">PREVIEW ONLY · NO FILE UPLOAD OR EXPORT YET</div></div>
        <div className="studio-copy"><p className="eyebrow">FOR PEOPLE WHO CREATE</p><h2>From one language to many.</h2><p>The planned workflow brings transcription, translation, voice direction, timing and export into one place — without making creators learn a complicated editing suite.</p><a className="button button-primary" href="mailto:hello@jangmi.app?subject=JANGMI%20Studio%20updates">Talk to JANGMI <span>↗</span></a></div>
      </div>
    </section>
  );
}
