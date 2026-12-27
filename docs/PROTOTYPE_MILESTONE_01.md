# JANGMI — Prototype Milestone 01: Controlled Hindi Dubbing Test

**Status:** Proposed first engineering experiment — not yet implemented  
**Date:** 28 December 2026  
**Budget rule:** Free tools only unless the founder explicitly approves a cost.

## 1. Purpose

Prove or disprove one narrow technical hypothesis before building a product:

> Can JANGMI produce understandable, natural Hindi dialogue for a short authorized video clip, keep the original video frames unchanged, and retain as much of the original music, ambience and sound effects as the available source material permits?

This milestone is an experiment, not a launch, production service or claim of superiority.

## 2. Keep the first test deliberately small

- **Input:** One 20–30 second video clip that JANGMI is authorized to process.
- **Language pair:** English speech → Hindi.
- **Output:** One video file with the original picture unchanged and a Hindi dubbed audio track.
- **Speakers:** Prefer one clearly audible speaker for the first pass; a second speaker can be a later test.
- **Scene:** Begin with clear dialogue and modest background sound. After the baseline works, test music under speech, overlapping speech, names, emotion and difficult accents.
- **No live capture in this milestone:** This test is an offline short-clip pipeline. Live Dub introduces separate capture, latency, buffering and synchronization problems and should not be mixed into the first experiment.

Why English → Hindi first: it gives us a concrete baseline and lets us inspect translation and pronunciation before expanding to Indian-language pairs. It does not mean Hindi is the only launch language.

## 2A. Selected starter sample

For the first run, use **Tears of Steel** by the Blender Foundation, a live-action/CGI short film released under **Creative Commons Attribution 3.0 (CC BY 3.0)**. The film's source page and Wikimedia Commons record identify the licence and attribution.

- **Suggested excerpt:** 00:23–00:45 (22 seconds). This contains a short English conversation between two characters, suitable for testing Hindi translation, line timing and assigning two distinct generic test voices.
- **Source/clip page:** [Tears of Steel — make a clip](https://invisiblenetwork.tv/title/title_000003). The page offers browser-based clipping up to 60 seconds and displays the film's credit/licence.
- **Licence evidence:** [Blender Foundation's film information](https://mango.blender.org/about/) and [Wikimedia Commons source file](https://commons.wikimedia.org/wiki/File:Tears_of_Steel_1080p.webm).
- **Transcript/timing reference:** [Tears of Steel transcript](https://invisiblenetwork.tv/title/title_000003/transcript) and [English subtitle file](https://commons.wikimedia.org/wiki/TimedText:Tears_of_Steel_1080p.webm.en.srt).

Required attribution if the clip or a derivative is shared: **“Tears of Steel” — © Blender Foundation, licensed under CC BY 3.0. Changes made: excerpted and dubbed into Hindi.** Include a link to the source and the licence, and do not imply Blender Foundation endorses JANGMI.

This is a suitable licensed sample, not a blanket permission to use unrelated commercial movie clips. If the clipper is unavailable on the phone, use the Commons source page and choose a smaller available resolution rather than downloading the 4K original.

## 3. Required processing stages

1. **Source validation:** Confirm permission/license, source format, duration and frame properties.
2. **Audio extraction:** Extract a working audio track without modifying the source video.
3. **Speech recognition (ASR):** Produce a timestamped transcript; manually correct errors for the baseline so ASR errors do not hide translation/TTS quality.
4. **Hindi adaptation:** Translate for natural spoken Hindi, preserving names, intent, tone and context. Keep a human-reviewed script for the first test.
5. **Voice generation:** Generate Hindi speech using a voice that is authorized for this test. Do not clone or imitate an identifiable actor's voice without explicit rights and consent. For this baseline, a permitted generic voice is acceptable; actor-identity preservation is a later, separately gated experiment.
6. **Timing:** Fit each spoken line to its intended time window without rushing speech unnaturally. Record any timing mismatch.
7. **Audio mix:** Compare (a) original audio, (b) generated Hindi speech alone, and (c) Hindi speech mixed with the available original non-dialogue audio. If speech cannot be separated cleanly, document the damage rather than claiming preservation.
8. **Muxing:** Combine the processed audio with the unchanged original video stream. Verify that frame dimensions, frame rate, duration and visual content remain unchanged.

## 4. Acceptance criteria

The first experiment is successful only if all mandatory checks pass:

| Area | Minimum evidence |
|---|---|
| Picture integrity | Output video uses the original video stream; no generated or altered frames; duration and frame properties are checked. |
| Hindi meaning | A fluent Hindi reviewer confirms that the spoken lines preserve the source meaning and names. |
| Speech intelligibility | Dialogue is clear and not clipped, badly distorted or obscured. |
| Timing | No obvious line overlaps, severe early/late delivery or cut-off endings. Record measured offsets where possible. |
| Soundtrack | Compare original and mixed audio. Report what music/effects remain and what is damaged; do not label it “preserved” without listening evidence. |
| Repeatability | Keep the exact input, settings, tools/model versions and output so the test can be repeated. |
| Cost transparency | Record any paid service, compute charge, storage or bandwidth. No paid use without explicit approval. |

A pass on this simple clip does not prove performance on films, multiple speakers, emotional scenes, all languages or live playback.

## 5. Test record

For each run, record:

- Clip title/source, license or written permission, and allowed use.
- Input file hash, duration, resolution, frame rate and audio properties.
- Source/target language and transcript corrections.
- Tools, model names/versions, settings and date.
- Voice source and evidence of authorization.
- Processing time, output duration, timing offsets and any failures.
- Human ratings for translation, pronunciation, voice naturalness, timing, music/effects retention and overall watchability.
- Actual cost, including zero-cost tools and any usage limits.
- Known defects and the next experiment.

Use a simple 1–5 rating scale and preserve written notes; a single score must not conceal a serious defect.

## 6. Privacy, rights and safety gates

- Use only a clip the founder owns, has permission to use, or can lawfully process under its license.
- Do not rip, download, capture or process DRM-protected streams or bypass platform restrictions.
- Do not upload private or confidential footage to third-party services without checking their terms and obtaining the necessary permission.
- Do not use a real actor's voice for cloning without documented authorization covering that use.
- Do not publish or distribute the result unless the source and generated voice permissions allow it.
- Keep test assets private and delete temporary copies when no longer needed.

## 7. Device and budget constraints

The founder currently works from an Android smartphone and has no approved compute budget. A smartphone browser is not a realistic environment for running heavy separation, speech-recognition and voice-generation models locally.

Therefore:
- Start with a tiny, controlled experiment and free tools/services only where their current limits and data terms are acceptable.
- Do not install a large model or promise on-device processing.
- Do not enter payment details, purchase credits, rent GPUs or subscribe to a service without explicit founder approval.
- If a free environment cannot complete a stage, stop and report the limitation; do not silently switch to a paid service.
- Keep each processing stage modular so a component can later be replaced with a JANGMI-owned model or better tool based on measured results.

## 8. Out of scope

- Android cross-app audio capture or browser extension.
- Live translation, low-latency streaming and playback synchronization.
- Netflix/Disney+ or other DRM-protected compatibility.
- Multi-speaker diarization and character voice continuity.
- Actor voice cloning or identity preservation.
- User accounts, payments, subscriptions, catalogue licensing or production hosting.
- Claims that JANGMI outperforms competitors.

## 9. Decision after the first test

- **Pass:** Repeat with music-under-dialogue and a second speaker; then evaluate a more demanding separation/mixing pipeline.
- **Partial pass:** Identify the failing stage and isolate it with a smaller experiment.
- **Fail:** Preserve the evidence, revise the hypothesis or choose a different technical route. Do not build a product UI around an unproven pipeline.

## 10. Current status

No dubbing engine or prototype is implemented by this document. This file defines the first test and its quality gates only.
