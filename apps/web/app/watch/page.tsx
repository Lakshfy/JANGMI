"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import { catalogueConcepts } from "@/lib/catalogue";

const categories = ["All", "Drama", "K-drama", "Sci-fi", "Animation", "Documentary"];
const languages = ["All languages", "Hindi", "Bengali", "Tamil", "Telugu", "Marathi", "Gujarati", "Kannada", "Malayalam", "English", "Korean", "Japanese"];

export default function WatchPage() {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState("All");
  const [language, setLanguage] = useState("All languages");

  const filtered = useMemo(() => catalogueConcepts.filter((item) => {
    const matchesQuery = `${item.name} ${item.type} ${item.description}`.toLowerCase().includes(query.toLowerCase());
    return matchesQuery && (category === "All" || item.type === category) && (language === "All languages" || item.availableAudio.includes(language));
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
        <label className="watch-search"><span aria-hidden="true">⌕</span><input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search stories or genres" aria-label="Search stories or genres" />{query && <button type="button" onClick={() => setQuery("")} aria-label="Clear search">×</button>}</label>
        <label className="watch-language-select"><span>Audio language</span><select value={language} onChange={(event) => setLanguage(event.target.value)}>{languages.map((item) => <option key={item}>{item}</option>)}</select></label>
      </div>
      <div className="watch-category-row" aria-label="Filter by genre">{categories.map((item) => <button key={item} type="button" className={category === item ? "watch-filter active" : "watch-filter"} onClick={() => setCategory(item)} aria-pressed={category === item}>{item}</button>)}</div>
      <div className="watch-results-head"><div><p className="eyebrow">EXPLORE THE UNIVERSE</p><h2>Find your next story</h2></div><span>{filtered.length} {filtered.length === 1 ? "concept" : "concepts"}</span></div>
      <div className="watch-grid">
        {filtered.map((item) => <Link href={`/watch/${item.slug}`} className="watch-card" key={item.id}>
          <span className={`watch-art ${item.tone}`}><i>{item.mark}</i><small>JANGMI ORIGINAL / CONCEPT</small></span>
          <span className="watch-card-meta"><b>{item.name}</b><small>{item.type} · Concept artwork</small></span><span className="watch-card-arrow" aria-hidden="true">↗</span>
        </Link>)}
      </div>
      {filtered.length === 0 && <div className="watch-empty"><span>⌕</span><h3>No stories found</h3><p>Try another search or clear one of the filters.</p><button type="button" className="button button-quiet" onClick={() => { setQuery(""); setCategory("All"); setLanguage("All languages"); }}>Clear all filters</button></div>}
      <div className="watch-rights-note"><span>✳</span><p><b>Built around licensed stories.</b> These are interface concepts, not available films or series. The real catalogue will appear as distribution and dubbing rights are secured.</p></div>
    </section>
  );
}
