# JANGMI — Application Architecture

**Status:** Initial architecture decision record (ADR). This is the implementation blueprint; the folders described below are scaffolding until their code is added and tested.

## 1. Architecture decision

Build JANGMI as a **modular monorepo** with a server-rendered web application and separately deployable media-processing services.

- **Web application:** Next.js App Router + TypeScript + React. Use server-rendered public pages for SEO and responsive client components for interactive product experiences.
- **API:** Python + FastAPI. Owns authentication integration, authorization, catalogue metadata, user projects, jobs, voice permissions, and application rules.
- **Media worker:** Python worker processes queued audio/video jobs. It must not run inside a normal web request or on the founder's phone.
- **Database:** PostgreSQL as the source of truth for users, profiles, catalogue metadata, rights, projects, jobs, voice permissions and audit events.
- **Media storage:** private object storage for authorized uploads, source assets, intermediate files and outputs. Store metadata and object keys in PostgreSQL, not media bytes in the database.
- **Job queue:** add a queue only when asynchronous processing is implemented. Long-running dubbing jobs must be durable, retryable and observable.
- **Shared contracts:** versioned API schemas and shared TypeScript types generated from or checked against the FastAPI OpenAPI contract.
- **Deployment:** provider-neutral initially. Keep local development and free-tier feasibility in mind; do not commit to a paid host, database, GPU, storage or API provider without founder approval.

## 2. Why this structure

1. Next.js supports server-rendered, crawlable public pages, metadata, route-level rendering and a unified web experience.
2. FastAPI/Python fits the audio/video ecosystem and keeps media processing independent of the web UI.
3. PostgreSQL provides transactional consistency for rights, jobs, user access and catalogue availability.
4. Workers isolate expensive, slow and failure-prone media tasks from interactive page requests.
5. A monorepo keeps the web, API, worker, contracts and documentation together while preserving service boundaries.
6. The first release should be a **modular monolith in behavior**, not a fleet of microservices. Split services only when scale, reliability or team ownership justifies it.

## 3. Proposed repository structure

```text
JANGMI/
├── apps/
│   └── web/                  # Next.js viewer, creator and public website
├── services/
│   ├── api/                  # FastAPI application and REST API
│   └── worker/               # Background media-processing jobs
├── packages/
│   └── contracts/            # Shared API schemas/types and compatibility rules
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SEO_STRATEGY.md
│   ├── PLATFORM_REQUIREMENTS.md
│   ├── LIVE_DUB_PRODUCT_REQUIREMENTS.md
│   └── ...
├── index.html                # Existing static landing page; retained during migration
├── browse.html               # Existing concept preview; noindex until real catalogue content exists
├── robots.txt
└── README.md
```

The current HTML pages remain available while the Next.js application is built. We should not delete or replace the existing experience until the new application has been tested and the deployment path is known.

## 4. Web application boundaries

The web app contains these route groups:

- **Public:** home, product explanations, language pages, help, policy pages, and authorized public title pages.
- **Watch:** catalogue discovery, title details, playback shell, watchlist and viewing preferences.
- **Live Dub:** supported-source setup, language/voice controls, session status, compatibility and failure states. Actual capture depends on supported browser/OS APIs and permissions.
- **Studio:** authorized media projects, upload status, job progress, review and export.
- **Account:** sign-in, profile, security, privacy, data export and deletion.
- **Admin (restricted):** rights records, content availability, reports, moderation, support and operational audit views.

Every private route must be protected by server-side authorization. Hiding a button or route in the browser is not access control.

## 5. API domain modules

Keep modules separated by business responsibility inside one FastAPI application initially:

| Module | Owns |
|---|---|
| Identity & access | User identity integration, sessions/tokens, roles, profiles and authorization |
| Catalogue | Titles, seasons, episodes, artwork, metadata, language tracks and regional availability |
| Rights & licensing | Rights holder, contract references, permitted territories, languages, terms, windows and usage permissions |
| Playback | Playback authorization, manifests/entitlements and playback session policy |
| Live Dub sessions | Session lifecycle, supported-source capability and user controls; no DRM circumvention |
| Studio projects | Authorized source assets, project settings, transcripts, versions and exports |
| Dubbing jobs | Job creation, status, retries, cancellation, progress and cost records |
| Voice permissions | Voice profile provenance, consent evidence, permitted uses, scope, expiry and withdrawal |
| Safety & moderation | Reports, review decisions, policy enforcement and appeals |
| Notifications | Verification, security notices, job completion and service messages |
| Audit & privacy | Security events, consent records, retention and deletion workflows |

## 6. Core data model (initial entities)

Design the database around stable IDs and explicit ownership. Exact columns and migrations will be specified before implementation.

- `User`, `Profile`, `Session`, `Role`
- `Title`, `Season`, `Episode`, `Genre`, `Language`, `Artwork`
- `RightsHolder`, `License`, `Territory`, `AvailabilityWindow`, `RightsGrant`
- `MediaAsset`, `MediaTrack`, `PlaybackEntitlement`
- `StudioProject`, `ProjectMember`, `Transcript`, `Speaker`, `DubVersion`
- `DubbingJob`, `JobEvent`, `UsageLedger`
- `VoiceProfile`, `VoiceConsent`, `ConsentEvent`
- `ContentReport`, `ModerationCase`, `AuditEvent`
- `PrivacyRequest`, `Notification`

Rights and availability are first-class data, not a note attached to a title. Playback must check territory, date window, language, platform and other contractual constraints before issuing access.

## 7. Media processing architecture

The API validates a request and creates a job. The worker performs processing and writes progress/results. The browser polls or subscribes to job status through an authenticated channel.

A future Studio pipeline may include:

1. Validate authorization, file type, duration, size and media metadata.
2. Store the source in private object storage and record its ownership/permission.
3. Extract audio and inspect tracks.
4. Speech recognition with timestamps and human correction where needed.
5. Speaker/turn detection where feasible.
6. Context-aware translation and terminology handling.
7. Authorized voice generation.
8. Dialogue separation/mixing with music and effects preservation where source quality permits.
9. Timing, loudness and quality checks.
10. Mux dubbed audio with the original video only when export is authorized.
11. Store a private output and provide time-limited access to the owner.
12. Apply retention, deletion, retry and cost-accounting rules.

A job must have explicit states (for example queued, validating, processing, quality_check, completed, failed, cancelled), structured errors, timestamps, retry policy and an auditable cost record. Do not report success until the output has been verified.

Live Dub is a separate low-latency streaming path. It must not be implemented as a large upload job. Browser/Android capture, buffering and synchronization are separate technical modules and must respect platform restrictions.

## 8. Security architecture requirements

- Authentication is handled by a proven identity implementation; do not invent password storage or cryptography.
- Every API request checks user, role, ownership, rights and resource scope on the server.
- Private media is stored in non-public buckets/containers and accessed with short-lived signed URLs after authorization.
- Secrets are supplied through environment configuration or a secrets manager and never committed to Git.
- Validate all inputs and media; enforce upload limits and safe file handling.
- Use TLS in transit, encryption at rest where supported, least privilege, rate limits and security event logging.
- Separate development, test and production environments.
- Record consent and rights provenance for voice profiles and content.
- Build retention/deletion into data design rather than treating it as a later manual task.
- Do not store raw payment-card details; payments are a later phase and must use an appropriate provider.
- Admin access requires strong authentication, least privilege and audit trails.

## 9. SEO and rendering architecture

- Render public marketing, product, help and eligible catalogue detail pages server-side.
- Use unique titles, descriptions, canonical URLs, Open Graph metadata and semantic headings.
- Add sitemap entries only for canonical public pages that should be indexed.
- Keep account, profile, Studio project, upload, transcript, private output, admin and personalized pages out of search.
- Search/filter/sort parameter combinations must not create indexable thin or duplicate pages.
- Add Movie/TVSeries/VideoObject structured data only when page content and eligibility genuinely support it.
- Localized routes must use correct language metadata and reciprocal hreflang where equivalent translations exist.
- Keep fictional catalogue concepts noindex; only real, authorized catalogue titles can become public title pages.
- Do not configure production canonical URLs or sitemap host until the production domain is chosen.

## 10. Observability and reliability

- Structured logs with request/job IDs; never log passwords, tokens, raw media or unnecessary personal data.
- Track API errors, worker failures, queue age, processing time, storage and bandwidth usage.
- Health/readiness checks for API, database, queue and workers.
- Database backups and tested restoration before real user data is accepted.
- Idempotent job handling to avoid duplicate charges or outputs after retries.
- Graceful cancellation and cleanup for abandoned jobs.
- Clear status and original-audio fallback for Live Dub failures.

## 11. Cost controls

- No paid provider or infrastructure is selected by this document.
- No always-on GPU or background worker until there is an approved need and budget.
- Enforce upload limits, duration limits, concurrency limits, per-user quotas and maximum job spend before enabling public processing.
- Track compute, storage, bandwidth, third-party model usage and retries per job.
- Reuse completed licensed catalogue language tracks only within the relevant rights and contract scope.
- Never promise unlimited free processing.

## 12. Implementation sequence

1. **Architecture and repo scaffold:** this document and service boundary READMEs. Preserve existing static pages.
2. **Web foundation:** Next.js + TypeScript, shared design tokens, responsive shell, accessible navigation and public SEO routes.
3. **API foundation:** FastAPI app, health endpoint, configuration validation, OpenAPI and structured errors.
4. **Data foundation:** PostgreSQL schema and migrations for identity references, catalogue, rights, projects and jobs.
5. **Secure identity:** authentication integration, server-side authorization, session handling and account recovery.
6. **Watch experience:** real catalogue metadata and rights-aware discovery before streaming.
7. **Studio foundation:** private projects, upload validation, job lifecycle and worker queue.
8. **Dubbing pipeline:** modular processing stages and quality/cost evaluation.
9. **Live Dub:** browser and Android experiments behind capability/permission checks.
10. **Launch readiness:** privacy, security, rights, moderation, monitoring, accessibility, SEO and legal review.

## 13. Explicit non-goals for this first foundation

- No payment system or subscription checkout.
- No production movie catalogue or streaming CDN.
- No DRM bypass or universal cross-app capture.
- No voice cloning without documented authorization.
- No claim that the dubbing engine is already trained or operational.
- No paid hosting, database, model API or GPU commitment.
- No microservices, Kubernetes or complex infrastructure before actual need.

## 14. Open decisions (defer until evidence is available)

- Production domain and hosting provider.
- Identity provider and session strategy.
- PostgreSQL provider and backup plan.
- Private object-storage provider and data region.
- Queue implementation and worker hosting.
- Video delivery/CDN and DRM/licensing approach for Watch.
- Browser extension and Android capture compatibility.
- Analytics provider and consent approach.
- Payment provider and launch-market compliance.

These decisions must be made with current provider terms, privacy requirements, expected traffic and an explicit cost review.
