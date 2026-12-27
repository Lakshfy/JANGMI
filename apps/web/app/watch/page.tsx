import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Watch",
  description: "Explore the JANGMI Watch experience. Licensed catalogue and playback are in development.",
  robots: { index: false, follow: true },
};

export default function WatchPage() {
  return (
    <section className="subpage section-wrap">
      <p className="eyebrow">JANGMI / 01</p>
      <h1>Your next story.<br /><span>In your language.</span></h1>
      <p className="subpage-lede">JANGMI Watch is being designed as a home for licensed films and series with multilingual audio experiences.</p>
      <div className="coming-panel">
        <span className="panel-kicker">THE CATALOGUE IS IN DEVELOPMENT</span>
        <div className="empty-art"><span>映</span><i>✳</i><b>कहानी</b></div>
        <h2>A world of stories is on the way.</h2>
        <p>This preview does not contain playable films, accounts or subscriptions yet. We will only add titles when the necessary distribution and dubbing rights are in place.</p>
        <a className="button button-primary" href="mailto:hello@jangmi.app?subject=JANGMI%20Watch%20updates">Get Watch updates <span>↗</span></a>
      </div>
    </section>
  );
}
