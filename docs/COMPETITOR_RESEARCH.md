# JANGMI — Competitor Research & Product Strategy

**Research date:** 28 December 2026  
**Status:** Desk research based on publicly available product pages and store listings. No hands-on product tests have been completed.

## Executive summary

Real-time AI dubbing for browser and mobile playback already exists. JANGMI must not position live dubbing, translated subtitles, mobile audio translation, or source-volume controls as inventions. Several products advertise overlapping capabilities.

The strategic opportunity is to build a broader multilingual entertainment platform around a shared dubbing technology foundation:

1. **JANGMI Watch** — a viewer experience for content JANGMI is licensed to offer.
2. **JANGMI Live Dub** — real-time dubbing for playback paths where audio capture is technically available and permitted.
3. **JANGMI Studio** — creator and business localization for content they own or are authorized to process.

The differentiation hypothesis is the combination of film-oriented voice/character consistency, careful dialogue replacement and soundtrack preservation, Indian-language quality, simple viewer UX, creator tools, and a licensed catalogue. These are goals to validate, not claims of current superiority.

## Competitor snapshot

| Product | Publicly advertised positioning | What JANGMI should learn |
|---|---|---|
| [DubTab](https://dubtab.com/) | Browser extension, desktop app and mobile app; live subtitles and AI dubbing. Its product pages describe short audio segments sent for speech recognition, translation and voice generation, and advertise roughly half-second delivery in some contexts. | Strong cross-device positioning and clear explanation of audio handling. Its own help/about pages state that mobile capture depends on what the operating system and app permit; copy-protected apps may block it. |
| [Livdub](https://www.livdub.com/) | Live dubbing for browser, desktop and mobile. Its site describes device-side capture and sending audio to Google Gemini using the customer's own API key; it advertises roughly two-second delay. | A bring-your-own-key model can reduce the vendor's handling of audio and shift model costs to the user, but adds setup and account/key-management friction. |
| [DubMog](https://get.dubmog.com/) | Real-time speech-to-speech translation and dubbing across browser and mobile products. Its public information says blocked audio capture will prevent dubbing and that its standard voice does not copy the original speaker's voice or move lips. | Be explicit about compatibility limits and distinguish translation voice from authorized voice identity preservation. |
| [AnyDub](https://anydub.pro/en/) | Browser video and meeting dubbing in 70+ languages; advertises source-volume controls and natural voices. | Source-volume controls are useful but are not the same as isolating dialogue while preserving music and effects. Test actual output rather than relying on feature labels. |
| [D-UB Live](https://d-ub.com/en/) | Chrome extension for live translation/dubbing of compatible browser content, with a no-video-download workflow. | A focused browser extension is a viable product category, but is not enough by itself to define JANGMI's broader value. |

### Evidence and caveats

- [DubTab official product page](https://dubtab.com/) and [About/how it works](https://dubtab.com/about) describe its browser, desktop and mobile experiences, short audio segments, claimed latency, provider use and mobile capture limitations.
- [DubTab Chrome Web Store listing](https://chromewebstore.google.com/detail/real-time-video-translato/eckchpcahbgbkngandbmcdpdokeoojbf) describes live translated subtitles and AI voice dubbing.
- [Livdub official site](https://www.livdub.com/) describes its Gemini bring-your-own-key flow and advertised delay; [Google Play listing](https://play.google.com/store/apps/details?id=com.livdub.android) describes its Android use cases.
- [DubMog extension page](https://get.dubmog.com/chrome-extension.html) and [About page](https://get.dubmog.com/about.html) describe supported experiences and audio-capture limitations.
- [AnyDub official site](https://anydub.pro/en/) describes browser video/meeting dubbing, source-volume controls and language claims.
- [D-UB official site](https://d-ub.com/en/) describes its Chrome Live extension.

All feature counts, compatibility claims, latency figures, pricing and privacy statements above are vendor claims or store-listing descriptions. They are not independently verified by JANGMI. Products and capabilities can change. This research is not an exhaustive market map and does not establish market share or product quality.

## Competitive reality: what is not unique

JANGMI must not claim to be first to offer:
- Live translation/dubbing while a video plays.
- Browser-tab audio capture and translated voice playback.
- Mobile live-dubbing experiences.
- Translated subtitles alongside generated speech.
- Multiple target languages.
- Original-audio/source-volume controls.
- A no-video-upload workflow for supported browser playback.

These capabilities already appear in competitor product descriptions.

## Differentiation hypotheses to test

### 1. Film-oriented voice and character continuity
Aim for authorized preservation of recognizable speaker identity, stable character voices across scenes and languages, and natural emotion/delivery. Voice identity cloning requires explicit rights/consent and safeguards. Never promise a perfect match.

### 2. Dialogue-focused audio replacement
Aim to replace or reduce speech while retaining music, ambience, effects and crowd sounds. A simple volume slider cannot achieve this. When dialogue and soundtrack are mixed together, source separation can damage non-dialogue audio; results must be measured on difficult scenes.

### 3. Indian-language-first quality
Prioritize Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada and Malayalam. Evaluate natural phrasing, pronunciation, names, code-switching, dialect coverage and cultural context with fluent human reviewers.

### 4. One coherent ecosystem
Use a shared dubbing pipeline and quality system across Watch, Live Dub and Studio. A viewer should not need to understand audio engineering or manage a complicated editing workflow.

### 5. Licensed entertainment catalogue
Build JANGMI Watch through direct agreements with rights holders and distributors. Confirm rights for territory, language, term, streaming/distribution, dubbing, voice use, marketing and any offline viewing. A partner's existing streaming rights do not automatically include sublicensing rights to JANGMI.

### 6. Transparent privacy and compatibility
Show when audio capture is active, what is transmitted, which processors receive it, whether anything is stored and how to delete it. Explain unsupported/DRM-restricted playback clearly. Do not promise universal support.

## Product strategy

JANGMI should be a multilingual entertainment platform powered by its own evolving dubbing system—not merely a thin wrapper around another provider's API and not merely another browser extension.

The technology can initially use modular open-source components and carefully selected external services where needed. JANGMI's own value should accumulate in orchestration, dialogue isolation/mixing, timing, context adaptation, speaker/character consistency, quality evaluation, user experience and eventually components that testing justifies owning or improving.

Do not attempt to train frontier-scale models from scratch on a phone or without compute/data budgets. Do not lock into a vendor before comparable tests.

## Recommended sequence

1. Test existing products with the same short, authorized clips and target languages.
2. Build a controlled JANGMI dubbing prototype and baseline quality/cost measurements.
3. Develop JANGMI Studio around authorized creator content and measurable quality improvements.
4. Prototype Live Dub on permitted browser audio; investigate Android compatibility separately.
5. Start conversations with independent rights holders/distributors after the viewer proposition and quality evidence are credible.
6. Build JANGMI Watch around signed content rights and reliable playback.

## Competitor test scorecard

For each product and test clip, record:
- Source and target language; clip duration; device, OS, browser and app.
- Whether capture works and whether the source is authorized/permitted.
- Translation accuracy, names, context and naturalness.
- Voice clarity, speaker distinction, emotion and consistency.
- End-to-end delay, interruptions and synchronization drift.
- Preservation of music, effects, ambience and overlapping speech.
- Captions, controls, fallback to original audio and accessibility.
- Privacy disclosures, audio retention and third-party processors.
- Price/credit use and measured cost per minute where observable.

Use the same clip, language pair, playback conditions and rating rubric. Keep raw observations separate from marketing claims. Do not test by bypassing DRM or platform restrictions.

## Budget and claims discipline

- No paid subscriptions, API usage, GPU rental or infrastructure commitments without the founder's explicit approval.
- Begin with short authorized clips and free/local tools where practical.
- Measure actual processing cost, latency and quality before setting prices.
- Do not claim JANGMI is better, more accurate, lower latency, more private or more compatible until repeatable evidence supports the claim.
- Do not claim any competitor's advertised features have been independently verified.

## Current JANGMI status

This document is strategy/research only. JANGMI does not yet have a working dubbing engine, production Live Dub extension/app, licensed movie catalogue or production streaming service.


---

## 28 December 2026 — focused Android live-dubbing competitor review

This addendum records a second, more focused desk-research pass using the vendors' public pages, Google Play listings and (for Livdub) its published privacy policy. It does not replace hands-on testing. Store figures and prices are snapshots and may change by region, account, promotion or app version.

### Livdub: bring-your-own Gemini key

**Publicly advertised features**
- Livdub's website advertises live dubbing across browser, desktop and mobile playback, including YouTube, courses, livestreams and podcasts.
- Its website advertises 79 languages, while the Google Play listing reviewed in this pass displayed 78. Treat the count as inconsistent rather than a confirmed capability count.
- Livdub advertises approximately two seconds of delay.
- Its BYOK setup asks the user to obtain a Google Gemini API key and add it to the app/extension.
- The Google Play listing reviewed in this pass described a free tier with daily limits/ads and a Plus offer advertised at US$5/month or US$50/year, with a three-day trial mentioned on the listing. These are listing snapshots, not a guaranteed price for every user or region.

**Privacy and data-flow distinction**
- Livdub's privacy policy says live audio is captured on the user's device and sent to Google Gemini Live using the user's own key; it says Livdub's servers are not in the live translation path and that Livdub does not store the live audio. It also says the key remains on the device.
- This does **not** mean audio stays entirely on the device: according to that policy, audio is sent to Google for processing and Google's terms/privacy practices apply.
- The same policy describes extension/session telemetry. The Google Play Data Safety disclosure separately indicates data categories the app may collect/share, including location, audio and personal information, and states encryption in transit and a deletion-request option.
- These disclosures are not necessarily contradictory: a vendor's claim that audio does not pass through its own servers is different from saying no third party receives audio. Neither disclosure is an independent security audit.

**JANGMI lesson:** BYOK can avoid putting a vendor's own server in the audio path and transfer usage charges to the user, but it adds setup friction and makes the experience dependent on a user's external account, key and provider limits. It is not a zero-cost or fully on-device architecture.

Sources: [Livdub website](https://www.livdub.com/), [Livdub privacy policy](https://www.livdub.com/privacy), [Livdub Google Play listing](https://play.google.com/store/apps/details?id=com.livdub.android).

### DubTab: Android capture permission and DRM boundary

- The Google Play listing advertises live translated subtitles and AI voice dubbing over supported apps, including YouTube, TikTok and Twitch, and support for 50+ languages.
- It describes an Android screen-capture permission prompt when the user starts a session. The listing says this permission is used to receive audio, not to read/save the screen or activate the microphone.
- The listing says copy-protected services such as Netflix and Disney+ and phone/video calls do not permit the required capture, so those sources cannot be translated through this method.
- It also describes controls for translated/dual captions and lowering the original audio on supported Android versions, plus file-based dubbing/export features.
- The listing reviewed was updated 25 December 2026 and showed 10K+ downloads. Store metadata is a snapshot and does not establish reliability or quality.

**JANGMI lesson:** Android cross-app dubbing is a real category, but it depends on OS capture permission and each source app's capture policy. A permission prompt is not a way around DRM. JANGMI must test supported playback paths and clearly communicate exclusions; it must not promise Netflix/Disney+ or universal app compatibility.

Source: [DubTab Google Play listing](https://play.google.com/store/apps/details?id=com.dubtab.app).

### DubMog: distinguish free standard mode from paid live mode

- The Google Play listing distinguishes a Standard experience from a Pro Live experience. Standard is described as offering on-device translation/voice features with a smaller language set; Pro Live is advertised for live dubbing across other apps with a larger language set and lower latency.
- The listing reviewed advertised 57 languages for Standard and 81 for Pro Live. It described Pro Live as requiring a strong internet connection and using a monthly allowance of Pro energy.
- The listing snapshot advertised Pro at US$9.99/month or US$79.99/year. These are not guaranteed local prices.
- The listing also describes file import/theater and export capabilities, and acknowledges that copy-protected apps or blocked audio capture can prevent live dubbing.
- The listing reviewed showed 10K+ downloads and a 5.0 rating from 237 reviews. Ratings and review counts change and should not be treated as independently validated product quality.

**JANGMI lesson:** Compare like with like. A free standard/file mode is not equivalent to a paid live cross-app mode. Test the exact tier and feature required, and record any limits, credits or usage allowances.

Source: [DubMog Google Play listing](https://play.google.com/store/apps/details?id=com.dubmog.app).

### Updated competitive conclusions

1. **Live dubbing is already available on Android and browser/desktop paths.** JANGMI cannot differentiate merely by saying it can translate audio from another app.
2. **Capture restrictions are a product boundary, not a minor implementation detail.** Android permission, source-app policy and DRM can determine whether a session is possible at all.
3. **Privacy wording must be precise.** "Not sent to our servers" is not the same as "processed only on-device"; name every external processor and explain the data path.
4. **A source-volume slider is not soundtrack preservation.** Lowering all original audio may also lower music and effects. JANGMI's dialogue-focused separation/mixing hypothesis still needs controlled A/B evidence.
5. **Feature counts and prices need dated snapshots.** Livdub's website and Play listing showed different language counts in this review. Competitor prices and tier limits should be rechecked before any public comparison.
6. **JANGMI's strongest potential differentiation remains the complete system:** authorized character/voice continuity, dialogue replacement with music/effects preservation, Indian-language quality, a simple viewer experience, Studio tools, and a directly licensed catalogue. These remain hypotheses until tested and rights secured.

### Evidence quality and next validation

This is desk research, not an independent product audit. Vendor websites and store descriptions establish what vendors advertise, not whether the feature works consistently. Privacy policies establish the vendor's stated practices, not independently audited behavior. Store reviews are anecdotal and may be unrepresentative.

The next meaningful test is a controlled comparison on short, authorized clips, recording the exact device/OS, app, subscription tier, source/target language, capture success, translation quality, audio quality, latency, interruptions, privacy disclosures and cost. Do not ask the founder to buy a subscription or enter an API key for this desk-research phase. Do not bypass DRM or other platform restrictions.
