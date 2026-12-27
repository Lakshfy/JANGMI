# JANGMI Live Dub — Product Requirements

**Status:** Product specification / research baseline. Not implemented.  
**Last updated:** 28 December 2026

## 1. Purpose

JANGMI Live Dub is intended to let a user watch content through a supported, permitted playback experience and hear translated speech while the original video continues playing.

The user should not need to download a large video and upload it to JANGMI just to try live dubbing. The video frames should remain unchanged. The user chooses a target language, starts dubbing, and can return to the original audio at any time.

This feature is one part of the JANGMI ecosystem, alongside JANGMI Watch (licensed catalogue) and JANGMI Studio (authorized creator/business localization).

## 2. User experience goals

- Select the source language or use automatic detection where reliable.
- Select the target language.
- Start and stop dubbing with a clear status indicator.
- Continue watching the original video; do not replace, crop, generate or modify video frames.
- Hear translated speech with controllable original-audio level where technically possible.
- Access captions as an optional aid.
- Pause/resume, switch back to original audio and report a problem.
- Receive an honest compatibility message when a site/app blocks audio capture or does not permit it.
- Avoid requiring the user to manage transcripts, editing timelines or exported files.

## 3. Product pillars

### JANGMI Watch
Licensed movies and series played directly within JANGMI. The catalogue and playback rights must be secured for the relevant territories and languages.

### JANGMI Live Dub
Real-time dubbing for supported external playback paths where audio capture is available and permitted. It does not provide rights to access, copy, download or redistribute the underlying content.

### JANGMI Studio
Dubbing/localization and export for creators and businesses using content they own or are authorized to process.

The three experiences should share core language, speaker, voice, quality and orchestration components where technically practical.

## 4. Technical approach and rollout

### Stage A — controlled prototype (first)

Use a short local or browser-played clip that JANGMI is authorized to process. Establish a measurable baseline before attempting broad platform support.

Prototype pipeline:
1. Capture a permitted audio stream or short audio chunks; do not capture microphone audio unless a separate feature explicitly needs it and the user consents.
2. Detect speech and identify speaker turns where feasible.
3. Recognize source speech with timestamps.
4. Translate with scene context, character names and dialogue history.
5. Generate speech using a selected authorized voice.
6. Mix translated dialogue with the original audio according to the tested audio strategy.
7. Play dubbed audio with buffering and synchronization controls.
8. Monitor delay, dropped chunks, errors and quality.

Start with short clips and a small number of language pairs. Measure end-to-end latency, translation quality, speaker consistency, audio artifacts and cost per minute.

### Stage B — browser extension experiment

A browser extension is the recommended first external-playback experiment because browser APIs can expose audio from a user-selected tab when the browser and site permit it.

Requirements:
- Request the minimum permissions necessary.
- Make capture opt-in for each session and visibly indicate when it is active.
- Capture only the selected tab's permitted audio.
- Do not read page content, credentials, browsing history or unrelated tabs.
- Stop capture immediately when the user stops or closes the session.
- Handle browser-internal pages, unsupported sites and capture failures gracefully.
- Do not bypass DRM, encrypted media protections, access controls or platform restrictions.
- Do not claim universal Netflix, streaming-service or website compatibility.

A browser extension is an experiment, not proof that all streaming services can be supported.

### Stage C — Android companion experiment

Android support is important to JANGMI's audience, but cross-app audio capture is controlled by Android and by each playback app. Some apps permit playback capture; others restrict or prohibit it, especially for protected content.

Requirements:
- Use only documented Android capture mechanisms and permissions.
- Test compatibility by Android version, device, playback app and content type.
- Clearly disclose when another app prevents capture.
- Do not assume an accessibility service grants audio-capture access.
- Do not attempt to circumvent app restrictions or DRM.
- Keep an original-audio fallback available.
- Do not promise universal cross-app dubbing.

### Stage D — official platform integrations

For reliable integration with streaming platforms, pursue official APIs, commercial agreements or playback partnerships. The platform and rights holder must authorize the required audio access, dubbing and distribution.

This is the preferred long-term route for supported services where extension or operating-system capture is unreliable or prohibited.

## 5. Audio and video quality requirements

### Video
- Preserve the original video frames and visual presentation.
- Live Dub must not generate replacement frames, alter faces, change the edit or modify the source video.
- Do not re-encode or download the video as a requirement for live dubbing.

### Dialogue and soundtrack
- Aim to translate/replace spoken dialogue while preserving music, sound effects, ambience, crowd noise and other non-dialogue audio.
- A simple reduction of the entire original audio track is not equivalent to dialogue isolation.
- When dialogue is mixed with music/effects, source separation can introduce artifacts or remove parts of the soundtrack. Quality is source-dependent and must be measured.
- Prefer authorized dialogue/music/effects stems or clean dialogue tracks when a content partner can provide them.
- Provide an adjustable original-audio level where possible and an immediate original-audio fallback.
- Never promise perfect soundtrack preservation.

### Voice and performance
- Preserve recognizable original speaker/character identity only with appropriate rights, consent and safeguards.
- Maintain stable character voice assignment across scenes where possible.
- Aim to preserve emotion and delivery such as whispering, shouting, crying, laughter and pauses.
- Offer alternative licensed voices where original-voice use is not authorized or the user prefers another voice.
- Do not clone a real person's voice without authorization.
- Do not promise perfect voice matching or lip synchronization.

## 6. Latency and synchronization

Live dubbing is a streaming pipeline, not instantaneous magic. Speech recognition, translation, voice generation, buffering and network conditions create delay.

Requirements:
- Measure end-to-end delay under realistic network/device conditions.
- Keep audio chunks small enough for responsiveness without causing unstable speech.
- Use buffering and timestamps to reduce gaps and drift.
- Handle overlapping speakers, rapid dialogue, silence and scene changes.
- When the system falls behind, prefer stable playback and clear status over cutting off speech unpredictably.
- Provide a pause/stop/original-audio fallback.
- Publish measured latency ranges only after repeatable tests; do not promise a fixed delay before testing.

## 7. User controls and accessibility

Planned controls:
- Source language (including automatic detection where supported).
- Target language.
- Voice selection from authorized options.
- Original-audio/dub mix where supported.
- Captions on/off and caption language.
- Start, pause, resume and stop.
- Return to original audio.
- Report mistranslation, wrong speaker, missing audio or synchronization issue.

Controls must be usable on small screens, keyboard-accessible where relevant, clearly labelled and compatible with reduced-motion preferences. Do not make animation the only way to communicate recording/capture status.

## 8. Privacy and security

- Explain what audio is captured, where it is processed, which third parties receive it and whether data is retained.
- Obtain clear consent before each capture session.
- Do not capture microphone input unless explicitly required, separately explained and consented to.
- Do not store original audio by default unless a documented feature requires it and the user agrees.
- Minimize temporary buffers and delete them when no longer needed.
- Encrypt data in transit and protect any retained data at rest.
- Keep API keys and service credentials out of extension source code and client-visible bundles.
- Use least-privilege extension permissions.
- Provide a clear stop control and visible capture indicator.
- Provide retention and deletion controls for any saved transcript or dubbed audio.
- Review third-party processors, their terms, data locations and retention before production use.

## 9. Legal and platform compliance

- Process only content the user or JANGMI is authorized to process, and only through playback/capture methods permitted by applicable law, rights agreements and platform terms.
- Do not bypass DRM, encryption, paywalls, access controls or technical restrictions.
- Do not scrape protected media, download it without authorization, or rehost it without distribution rights.
- Live dubbing does not grant a right to distribute the original video or its dubbed version.
- Obtain appropriate rights for dialogue translation, dubbing, voice identity, music, sound effects, distribution and territories as applicable.
- Respect privacy, copyright, publicity/personality and voice-related rights in relevant jurisdictions.
- Provide a takedown/contact process and abuse reporting for any user-generated or shared output.
- Have qualified legal counsel review the product, data flows, terms and target markets before public launch.

## 10. Reliability and failure behavior

- If capture stops, notify the user and stop presenting stale dubbed audio as live.
- If translation or voice generation fails, allow immediate return to original audio.
- Detect and report unsupported playback paths without trying to circumvent them.
- Avoid duplicated, repeated or severely overlapping translated speech after reconnects.
- Recover gracefully from network changes and app/browser suspension.
- Never silently switch to microphone capture or another audio source.

## 11. Evaluation and acceptance tests

A prototype is not ready for wider testing until it can pass a repeatable evaluation on authorized test clips.

Measure:
- Capture success/failure by browser, OS, device and playback source.
- End-to-end latency distribution, not just best-case latency.
- Translation accuracy, context, names and naturalness, reviewed by fluent speakers.
- Speaker attribution and character consistency.
- Voice clarity, emotional delivery and intelligibility.
- Preservation of music, effects, ambience and overlapping speech.
- Audio gaps, repeats, clipping, drift and synchronization.
- CPU, memory, battery/network use where applicable.
- Cost per processed minute and per active viewing hour.
- Privacy disclosures, consent, retention and deletion behavior.

Use a fixed test set and the same scoring rubric when comparing JANGMI with other products. Keep human review separate from automated metrics.

## 12. Budget and implementation constraints

- No paid API, subscription, GPU, cloud service or infrastructure commitment without explicit founder approval.
- Begin with free/local tools and short authorized clips where practical.
- Do not run an always-on paid GPU for an unvalidated prototype.
- Track costs per minute and impose usage limits before any public paid beta.
- Do not select a permanent model/vendor until comparable quality, latency, privacy and cost tests are complete.
- The founder currently develops from an Android phone with limited local compute; workflows must not depend on running large models locally on that phone.

## 13. Launch gates

Do not launch publicly until:
- Supported sources and limitations are accurately described.
- Rights and platform compliance have been reviewed.
- Consent, capture indicators, stop controls and privacy disclosures work.
- Audio fallback and error recovery are reliable.
- Security review covers extension permissions, credentials, transport and retained data.
- Quality and cost have been tested on representative clips and language pairs.
- Support, abuse reporting and deletion processes exist.

## 14. Current status

This is a product requirements document only. No browser extension, Android companion app, live audio pipeline, platform integration or production Live Dub feature has been built or validated.
