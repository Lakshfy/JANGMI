"use client";

import { useState } from "react";

type Props = { title: string; languages: string[] };

export function PlaybackPreview({ title, languages }: Props) {
  const [audio, setAudio] = useState(languages[0] ?? "Original");
  const [subtitles, setSubtitles] = useState(true);
  const [voiceMode, setVoiceMode] = useState("Original voice identity (planned)");

  return (
    <section className="playback-preview" aria-label="Playback interface preview">
      <div className="playback-screen">
        <div className="playback-screen-glow" />
        <div className="playback-symbol">映</div>
        <span className="playback-preview-label">PLAYER INTERFACE PREVIEW</span>
        <div className="playback-message"><b>{title}</b><small>Video playback will appear here when licensed media is connected.</small></div>
        <div className="playback-controls"><span>▶</span><div className="playback-track"><i /></div><span>--:-- / --:--</span><span>⚙</span></div>
      </div>
      <div className="playback-settings">
        <div><label htmlFor="audio-language">Audio language</label><select id="audio-language" value={audio} onChange={(event) => setAudio(event.target.value)}>{languages.map((language) => <option key={language}>{language}</option>)}</select></div>
        <div><label htmlFor="voice-mode">Voice preference</label><select id="voice-mode" value={voiceMode} onChange={(event) => setVoiceMode(event.target.value)}><option>Original voice identity (planned)</option><option>Alternative authorized voice (planned)</option></select></div>
        <label className="playback-subtitles"><input type="checkbox" checked={subtitles} onChange={(event) => setSubtitles(event.target.checked)} /> Subtitles {subtitles ? "on" : "off"} <span>Preview control</span></label>
      </div>
      <p className="playback-disclaimer">These controls demonstrate the intended experience only. No video or audio is being streamed, translated or generated yet.</p>
    </section>
  );
}
