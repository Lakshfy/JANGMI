# JANGMI

**Same movie. Same voices. Every language.**

JANGMI is a multilingual video dubbing and viewing platform designed to make high-quality localization simple for everyday viewers and creators.

## Product vision

A viewer should be able to find or access an authorized video, choose a language, and watch it dubbed inside JANGMI. Editing should be optional, not required.

Creators should also be able to localize videos they own or are authorized to use and export the result.

## Core quality principles

- Preserve the original video frames and visuals by default.
- Preserve background music, sound effects, ambience, and other non-dialogue audio as faithfully as possible.
- Translate and replace spoken dialogue while retaining timing and speaker/character consistency.
- Preserve a speaker's recognizable voice identity only when the required rights and consent are in place; offer alternative authorized voices.
- Keep emotion, delivery, and synchronization as natural as the technology allows.
- Make the workflow simple; advanced editing remains optional.

## Initial language priorities

Hindi, Bengali, Tamil, Telugu, Marathi, Gujarati, Kannada, Malayalam, and English.

## Development approach

JANGMI will begin with a carefully tested prototype and a modular, hybrid technology approach. Open-source components and temporary external services may be evaluated, but JANGMI's long-term advantage should come from its own orchestration, audio-preservation workflow, translation adaptation, synchronization, quality checks, and easy viewing experience.

We will progressively own or improve core components when testing shows a meaningful quality, cost, or reliability benefit. We will not claim to train large models from scratch on consumer hardware.

## Responsible media access

The prototype may process local files that users own or are authorized to use. The long-term in-app viewing catalogue requires appropriate licenses, distribution agreements, or authorized integrations. JANGMI will not bypass DRM or download, modify, or rehost protected streams without permission.

Voice cloning or identity preservation requires appropriate authorization and safeguards against impersonation and abuse.

## Product experiences

- **JANGMI Watch:** a future licensed movie and series catalogue.
- **JANGMI Live Dub:** real-time dubbing for supported and permitted external playback paths; compatibility is not universal.
- **JANGMI Studio:** creator and business localization for authorized content.

See [Competitor Research & Product Strategy](docs/COMPETITOR_RESEARCH.md) and [JANGMI Live Dub Product Requirements](docs/LIVE_DUB_PRODUCT_REQUIREMENTS.md) for the research baseline and detailed requirements. These are plans, not implemented features.

## Prototype scope

1. Establish and validate the web application foundation.
2. Build a simple, mobile-friendly experience.
3. Add an authorized local-video prototype workflow.
4. Test speech recognition, speaker detection, translation, voice generation, audio mixing, and synchronization on short clips.
5. Measure quality and real processing cost before choosing a scalable architecture or pricing.
6. Investigate licensed content access for the future viewer experience.

## Budget principle

Start with free tools and free tiers wherever practical. No paid service, subscription, or infrastructure commitment should be made without explicit approval.

## Application architecture

The initial architecture and service boundaries are documented in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Repository scaffold:
- `apps/web/` — initial Next.js + TypeScript web application with homepage and Watch, Live Dub, and Studio preview routes.
- `services/api/` — planned FastAPI backend.
- `services/worker/` — planned asynchronous media worker.
- `packages/contracts/` — shared API contract guidance.

The web app is now scaffolded, but its preview routes are not connected to real streaming, dubbing, upload, or export services. The API, worker, database, and media pipeline remain planned. Existing static HTML pages remain in place during the migration.

## SEO

See [SEO Strategy & Implementation Plan](docs/SEO_STRATEGY.md). SEO is part of the platform foundation; indexing, canonical URLs, sitemap submission, and webmaster verification depend on confirming the production domain and publishing real public content.

## Project status

Architecture documented; initial web app runtime scaffolded. The API runtime, database, worker, dubbing pipeline, content catalogue, and production playback system are not implemented yet.
