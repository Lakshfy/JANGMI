# JANGMI Business Strategy

**Status:** Strategic direction approved; commercial terms and launch decisions remain unvalidated.

## 1. Long-term vision

JANGMI aims to become a multilingual entertainment platform where viewers can discover and watch authorized movies and series in their preferred languages, powered by JANGMI's dubbing technology.

JANGMI should build and own its core product experience and progressively develop differentiated dubbing technology. It should not become merely a thin wrapper around a third-party API.

## 2. Two complementary business lines

### A. JANGMI viewer platform — long-term priority

- Build a catalogue of movies and series that JANGMI is contractually authorized to distribute.
- Negotiate with studios, distributors, aggregators and other rights holders.
- Confirm territory, language, term, platform, promotional, subtitle, dubbing, music and other relevant rights in each agreement.
- Offer licensed viewing through JANGMI, subject to the actual rights granted.
- Explore revenue-share, minimum-guarantee and fixed-license structures only after demand, rights and economics are understood.

A platform's existing licence to stream a title does not automatically authorize JANGMI to stream, modify, dub, download or redistribute it. Any integration must be officially authorized and technically permitted. Never bypass DRM or platform access controls.

### B. B2B localization — complementary revenue stream

- Offer authorized dubbing/localization to studios, distributors, production houses and streaming services.
- Use this business to validate quality, learn partner requirements, build relationships and potentially generate revenue before JANGMI has a large viewer catalogue.
- Preserve JANGMI's independent viewer-platform ambition; B2B work must not turn the company into only an outsourced service.

## 3. Shared technology

Both business lines should use a shared dubbing platform and quality system, including:

- Speech recognition and speaker/character tracking.
- Translation adapted to context, timing and character voice.
- Authorized voice generation and consent management.
- Dialogue separation and remixing that preserves original music and sound effects as faithfully as possible.
- Timing, synchronization, quality assurance and human correction workflows.
- Media processing, storage, delivery and observability.

Use modular components and evaluate open-source and commercial options based on quality, licence terms, security, cost and performance. Progressively replace external components only when JANGMI's own alternatives are demonstrably better or more economical. Do not claim perfect voice identity or soundtrack preservation without evidence.

## 4. Partnership strategy

Prioritize a staged approach:

1. Validate the dubbing workflow with short videos that the team has rights to process.
2. Prepare a demonstration and measured quality/cost report.
3. Approach independent producers, smaller distributors and rights aggregators with suitable catalogues.
4. Negotiate a small pilot with clearly defined title, territory, language, term, platform, rights, revenue share, reporting, takedown and quality responsibilities.
5. Use pilot results to approach larger rights holders and streaming platforms.
6. Explore official platform integrations only where the partner grants the required rights and access.

No partnership, catalogue, integration or licence should be described as secured until a signed agreement and operational access exist.

## 5. Revenue possibilities (not yet approved prices)

Potential revenue sources:

- Viewer subscriptions for licensed catalogue access.
- Advertising on eligible free viewing tiers, if commercially and legally appropriate.
- Per-title rental or purchase where rights permit.
- B2B dubbing/localization fees.
- Enterprise licensing or technology agreements.
- Revenue sharing with rights holders and distribution partners.

Do not finalize prices or promise a free tier until unit economics, licensing terms, taxes, payment fees, customer support and infrastructure costs are measured.

## 6. Unit economics and loss prevention

Track at minimum:

- Processing cost per source minute and per output language.
- GPU/compute time and retry rate.
- Human review and correction cost.
- Storage cost per title and retention period.
- Delivery cost per viewing hour and per active viewer.
- Payment fees, refunds, chargebacks, taxes and support costs.
- Rights/licensing cost and revenue share per title.
- Customer acquisition cost, conversion, retention and contribution margin.

For each paid job or licensed title, estimate variable costs and expected revenue before committing. Apply quotas, job limits, spending alerts, rate limits and approval gates. Set a maximum acceptable loss for every pilot. Stop or redesign workflows that exceed their approved budget.

A positive contribution margin is not the same as company-wide profitability: fixed costs, legal work, staffing, marketing, taxes and reserves must also be covered.

## 7. Rights, safety, privacy and security

- Process only media the user or JANGMI is authorized to use.
- Obtain explicit, documented authorization for voice cloning and voice likeness use.
- Do not bypass DRM, scrape protected streams, or assume a URL grants processing or distribution rights.
- Secure uploads, restrict access, encrypt sensitive data and define deletion/retention periods.
- Provide reporting, takedown, complaint and dispute workflows.
- Use age ratings and age-appropriate access controls; determine any stronger age assurance requirements with qualified legal advice.
- Publish accurate terms, privacy notices, refund rules and content policies.
- Obtain jurisdiction-specific legal review before public commercial launch.

## 8. Build and funding principles

- Keep the early prototype within free allowances where possible.
- No paid service, cloud upgrade, model API, advertising spend, hiring or content licence without founder approval.
- Do not store large video, audio or model files in the Git repository.
- Separate code hosting from production hosting and media delivery.
- Build in stages and validate each stage before increasing commitments.
- Maintain backups, monitoring, incident response and a documented recovery plan before production launch.

## 9. Decision gates

Do not move to the next commercial stage until the preceding gate is met:

1. **Prototype gate:** short authorized clips can pass through the workflow.
2. **Quality gate:** measured results meet defined standards for translation, speaker consistency, timing and soundtrack preservation.
3. **Cost gate:** repeatable cost per minute/language is known and fits a plausible price.
4. **Rights gate:** written authorization covers the intended processing and distribution.
5. **Pilot gate:** a small controlled pilot demonstrates user demand and positive or deliberately capped economics.
6. **Launch gate:** security, privacy, legal, support, payment, monitoring and recovery requirements have been reviewed.

## 10. Current status

This document records the approved strategic direction, not completed capabilities or secured partnerships. JANGMI does not yet have a production dubbing engine, licensed catalogue, streaming distribution agreements, payment system or production infrastructure. These must be built, tested and negotiated before being offered to customers.
