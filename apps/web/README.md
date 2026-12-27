# JANGMI Web Application

Planned implementation: Next.js App Router, TypeScript and React.

Responsibilities:
- Public, server-rendered SEO pages.
- JANGMI Watch viewer experience.
- JANGMI Live Dub interface and supported-source session controls.
- JANGMI Studio project interface.
- Account, privacy and profile settings.

Rules:
- Keep public routes crawlable and private routes authenticated/noindex.
- Call the API for business data; never trust client-only authorization.
- Keep secrets and privileged credentials out of browser bundles.
- Use accessible, mobile-first components and reduced-motion support.
- Do not display fictional catalogue concepts as available titles.

No app runtime has been added yet. See [architecture](../../docs/ARCHITECTURE.md) before implementation.
