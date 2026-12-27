import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "Live Dub",
  description: "Learn about JANGMI Live Dub, a real-time multilingual audio experience in development.",
  robots: { index: false, follow: true },
};

export default function LiveDubPage() {
  return (
    <section className="subpage section-wrap">
      <p className="eyebrow">JANGMI / 02</p>
      <h1>Keep watching.<br /><span>Understand more.</span></h1>
      <p className="subpage-lede">Live Dub is being built to make supported video playback understandable in another language, without changing the original picture.</p>
      <div className="live-demo">
        <div className="demo-window"><div className="demo-top"><span /><span /><span /><b>JANGMI LIVE DUB · CONCEPT</b></div><div className="demo-scene"><div className="scene-sun" /><div className="scene-hill hill-a" /><div className="scene-hill hill-b" /><div className="scene-caption">Original video stays as it is.</div></div><div className="demo-controls"><span>Ⅱ</span><div className="progress"><i /></div><span>00:18</span></div></div>
        <div className="demo-info"><p className="eyebrow">THE IDEA</p><h2>One tap to hear another language.</h2><p>Our target is synchronized translated speech with the original atmosphere retained. Real-time capture and playback compatibility will depend on the device, app and content protections.</p><span className="status-label">IN DEVELOPMENT</span></div>
      </div>
      <div className="feature-strip"><div><b>01</b><h3>Understand</h3><p>Natural, context-aware translation.</p></div><div><b>02</b><h3>Recognize</h3><p>Consistent character voices where authorized and technically possible.</p></div><div><b>03</b><h3>Stay immersed</h3><p>Keep the original visuals, music and atmosphere in focus.</p></div></div>
    </section>
  );
}
