"use client";

import { useMemo, useState } from "react";

type TitleCard = {
  id: number;
  name: string;
  type: string;
  language: string;
  tone: string;
  mark: string;
  description: string;
};

const titles: TitleCard[] = [
  { id: 1, name: "Beyond the Monsoon", type: "Drama", language: "Hindi", tone: "rose", mark: "雨", description: "A family drama concept set across changing seasons." },
  { id: 2, name: "Neon Seoul", type: "K-drama", language: "Korean", tone: "violet", mark: "서울", description: "A city romance concept under neon skies." },
  { id: 3, name: "The Last Orbit", type: "Sci-fi", language: "English", tone: "blue", mark: "◎", description: "A science-fiction concept at the edge of space." },
  { id: 4, name: "Paper Kingdom", type: "Animation", language: "Japanese", tone: "gold", mark: "紙", description: "An animated adventure concept drawn from imagination." },
  { id: 5, name: "River of Stars", type: "Documentary", language: "Bengali", tone: "teal", mark: "✳", description: "A nature documentary concept about life along a river." },
  { id: 6, name: "Little Big Worlds", type: "Animation", language: "Hindi", tone: "pink", mark: "世", description: "A family animation concept for all ages." },
];

const categories = ["All", "Drama", "K-drama", "Sci-fi", "Animation", "Documentary"];
const languages = ["All languages", "Hindi", "Bengali", "Tamil", "Telugu", "Marathi", "Gujarati", "Kannada", "Malayalam", "English", "Korean", "Japanese"];

export default function WatchPage() {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("All");
  const [language, setLanguage] = useState("All languages");
  const [selected, setSelected] = useState<TitleCard | null>(null);

  const filtered = useMemo(() => titles.filter((item) => {
    const matchesQuery = `${item.name} ${item.type} ${item.description}`.toLowerCase().includes(query.toLowerCase());
    return matchesQuery && (category === "All" || item.type === category) && (language === "All languages" || item.language === language);
  }), [query, category, language]);

  return (
    <section className="watch-page section-wrap">
      <div className="watch-heading">
        <div>
          <p className="eyebrow">JANGMI / WATCH</p>
          <h1>Stories without<br /><span>language limits.</span></h1>
          <p className="subpage-lede">A multilingual home for films and series. Find a story, choose your language, and let the world open up.</p>
        </div>
        <div className="watch-language-note"><span className="language-orbit">文</span><b>One story.</b><b>Many voices.</b><small>MADE FOR EVERY LANGUAGE</small></div>
      </div>

      <div className="watch-toolbar">
        <label className="watch-search">
          <span aria-hidden="true">⌕</span>
          <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search stories or genres" aria-label="Search stories or genres" />
          {query && <button type="button" onClick={() => setQuery("")} aria-label="Clear search">×</button>}
        </label>
        <label className="watch-language-select">
          <span>Audio language</span>
          <select value={language} onChange={(event) => setLanguage(event.target.value)}>
            {languages.map((item) => <option key={item}>{item}</option>)}
          </select>
        </label>
      </div>

      <div className="watch-category-row" aria-label="Filter by genre">
        {categories.map((item) => (
          <button key={item} type="button" className={category === item ? "watch-filter active" : "watch-filter"} onClick={() => setCategory(item)} aria-pressed={category === item}>{item}</button>
        ))}
      </div>

      <div className="watch-results-head">
        <div><p className="eyebrow">EXPLORE THE UNIVERSE</p><h2>Find your next story</h2></div>
        <span>{filtered.length} {filtered.length === 1 ? "concept" : "concepts"}</span>
      </div>

      <div className="watch-grid">
        {filtered.map((item) => (
          <button type="button" className="watch-card" key={item.id} onClick={() => setSelected(item)}>
            <span className={`watch-art ${item.tone}`}><i>{item.mark}</i><small>JANGMI ORIGINAL / CONCEPT</small></span>
            <span className="watch-card-meta"><b>{item.name}</b><small>{item.type} · Concept artwork</small></span>
            <span className="watch-card-arrow" aria-hidden="true">↗</span>
          </button>
        ))}
      </div>

      {filtered.length === 0 && <div className="watch-empty"><span>⌕</span><h3>No stories found</h3><p>Try another search or clear one of the filters.</p><button type="button" className="button button-quiet" onClick={() => { setQuery(""); setCategory("All"); setLanguage("All languages"); }}>Clear all filters</button></div>}

      <div className="watch-rights-note"><span>✳</span><p><b>Built around licensed stories.</b> These are interface concepts, not available films or series. The real catalogue will appear as distribution and dubbing rights are secured.</p></div>

      {selected && <div className="watch-modal-backdrop" role="presentation" onMouseDown={(event) => { if (event.target === event.currentTarget) setSelected(null); }}>
        <section className="watch-modal" role="dialog" aria-modal="true" aria-labelledby="watch-modal-title">
          <button className="watch-modal-close" type="button" onClick={() => setSelected(null)} aria-label="Close details">×</button>
          <p className="eyebrow">CONCEPT PREVIEW · NOT AVAILABLE TO STREAM</p>
          <h2 id="watch-modal-title">{selected.name}</h2>
          <p>{selected.description}</p>
          <div className="watch-modal-tags"><span>{selected.type}</span><span>Concept language: {selected.language}</span><span>Multilingual audio: planned</span></div>
          <button type="button" className="button button-primary" onClick={() => setSelected(null)}>Back to discovery <span>↗</span></button>
        </section>
      </div>}
    </section>
  );
}
