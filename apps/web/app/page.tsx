import Link from "next/link";

const pillars = [
  { number: "01", title: "Watch", tag: "A world of stories", copy: "A growing destination for licensed films and series, ready to experience in the language that feels like yours.", href: "/watch", action: "Explore Watch" },
  { number: "02", title: "Live Dub", tag: "Stay where you are", copy: "Aiming to translate supported playback in real time, while leaving the original picture untouched.", href: "/live-dub", action: "Discover Live Dub" },
  { number: "03", title: "Studio", tag: "Make every story travel", copy: "A simpler way for creators and rights holders to localize authorized video for more audiences.", href: "/studio", action: "Explore Studio" },
];

export default function HomePage() {
  return (
    <>
      <section className="hero section-wrap">
        <div className="hero-copy">
          <div className="eyebrow"><span className="live-dot" /> THE WORLD, IN YOUR LANGUAGE</div>
          <h1>Same movie.<br /><span>Same voices.</span><br />Every language.</h1>
          <p className="hero-lede">Stories connect us. Language should never get in the way. JANGMI is building a more natural way to experience video across languages.</p>
          <div className="hero-actions">
            <Link className="button button-primary" href="/watch">Explore JANGMI <span>↗</span></Link>
            <a className="button button-quiet" href="#our-approach">See how it works <span>↓</span></a>
          </div>
          <p className="hero-note">An early product build. Features are being developed.</p>
        </div>
        <div className="hero-art" aria-label="Abstract layered sound-wave artwork">
          <div className="orbit orbit-one" /><div className="orbit orbit-two" />
          <div className="sound-core"><span>声</span><i>J</i></div>
          <div className="art-label art-label-top">LANGUAGE IS NO BARRIER</div>
          <div className="art-label art-label-bottom">ONE STORY · MANY VOICES</div>
          <div className="art-chip chip-one">हिन्दी</div><div className="art-chip chip-two">日本語</div><div className="art-chip chip-three">বাংলা</div>
        </div>
      </section>

      <section className="ticker" aria-label="Supported language priorities">
        <div>HINDI <b>✳</b> BENGALI <b>✳</b> TAMIL <b>✳</b> TELUGU <b>✳</b> MARATHI <b>✳</b> GUJARATI <b>✳</b> KANNADA <b>✳</b> MALAYALAM <b>✳</b> ENGLISH <b>✳</b></div>
      </section>

      <section className="section-wrap pillars-section" id="our-approach">
        <div className="section-heading">
          <div><p className="eyebrow">ONE TECHNOLOGY. THREE EXPERIENCES.</p><h2>Enjoy stories.<br /><span>Not language barriers.</span></h2></div>
          <p>From discovering something to watch, to understanding a video already playing, to creating a localized version — JANGMI is designed around the way people actually enjoy video.</p>
        </div>
        <div className="pillar-grid">
          {pillars.map((item) => (
            <article className="pillar-card" key={item.number}>
              <div className="card-topline"><span>{item.number} / JANGMI</span><span className="card-arrow">↗</span></div>
              <p className="eyebrow">{item.tag}</p><h3>{item.title}</h3><p className="card-copy">{item.copy}</p>
              <Link className="text-link" href={item.href}>{item.action} <span>→</span></Link>
            </article>
          ))}
        </div>
      </section>

      <section className="manifesto">
        <div className="section-wrap manifesto-inner">
          <p className="eyebrow">THE JANGMI PROMISE</p>
          <h2>Keep the story.<br /><span>Bring every voice closer.</span></h2>
          <p>Our goal is to preserve the feeling of the original performance — the character, emotion and atmosphere — while making stories accessible in more languages.</p>
        </div>
      </section>

      <section className="section-wrap build-note">
        <div><p className="eyebrow">BUILT WITH INTENTION</p><h2>Quality before shortcuts.</h2></div>
        <p>JANGMI is being built step by step. Voice identity, soundtrack preservation, timing, permissions and content rights are core product requirements — not afterthoughts.</p>
      </section>
    </>
  );
}
