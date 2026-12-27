# JANGMI Web Application

The first Next.js App Router runtime is now scaffolded here with TypeScript, React and a custom responsive CSS design system.

## Current routes

- `/` — JANGMI product homepage
- `/watch` — Watch product preview
- `/live-dub` — Live Dub product preview
- `/studio` — Studio product preview

These are honest product previews, not functioning streaming, dubbing, upload or export services. No catalogue titles are represented as available.

## Run locally

Requirements: Node.js 20.9 or newer and npm.

```bash
cd apps/web
npm install
npm run dev
```

Then open http://localhost:3000.

For a production build:

```bash
npm run lint
npm run build
npm run start
```

## Implementation rules

- Keep public pages server-rendered for SEO.
- Keep private routes authenticated and noindex.
- Call the API for business data; never trust client-only authorization.
- Keep secrets and privileged credentials out of browser bundles.
- Use accessible, mobile-first components and reduced-motion support.
- Do not display fictional catalogue concepts as available titles.
- Do not add paid infrastructure or providers without founder approval.

The app currently uses placeholder-safe metadata and remains noindex until the production domain and launch readiness are confirmed. See [architecture](../../docs/ARCHITECTURE.md).
