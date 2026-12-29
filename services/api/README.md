# JANGMI API

Python + FastAPI service with an in-memory demo mode and an optional PostgreSQL-backed catalogue repository.

## Run locally

From this directory:

\`\`\`bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
\`\`\`

On Windows, activate with \`.venv\\Scripts\\activate\`. Open \`/docs\` for the interactive API documentation and \`/health\` for the health check.

## Endpoints

- \`GET /health\` — service health and active catalogue mode.
- \`GET /api/v1/catalogue\` — public catalogue metadata. Optional query parameters: \`search\`, \`genre\`, \`language\`.
- \`GET /api/v1/catalogue/{slug}\` — one public title record.

## Database connection

1. Install dependencies with \`pip install -r requirements.txt\`.
2. Create a PostgreSQL development database and apply \`migrations/001_catalogue_rights.sql\`.
3. Optionally apply \`migrations/dev_seed_concepts.sql\` only to a development database.
4. Set \`DATABASE_URL\` in the API process environment using the SQLAlchemy URL form:
   \`postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE\`.
5. Restart the API. The health endpoint should report \`catalogue_mode: database\` and \`database: connected\`.

Leave \`DATABASE_URL\` unset to use the clearly labelled in-memory demo catalogue. Do not commit credentials to GitHub. The API does not silently fall back to demo data if a configured database fails: it returns HTTP 503 instead.

## Database foundation

- PostgreSQL schema: \`migrations/001_catalogue_rights.sql\`.
- Optional fictional development seed: \`migrations/dev_seed_concepts.sql\` (never run in production).
- SQLAlchemy connection handling: \`app/database.py\`.
- Read-only public catalogue queries: \`app/repository.py\`.
- Schema includes titles, languages, audio tracks, rights holders, licenses, title grants, territories, permitted languages and platforms.
- The SQL playback function \`jangmi_can_play_title\` fails closed unless the title, ready track, active license/grant, date window, territory, language and platform all match. Dub tracks require explicit dubbing permission.
- Public catalogue endpoints return metadata only. They do not authorize playback or expose private contract details.

## Studio backend

See [STUDIO.md](STUDIO.md). Migration `migrations/002_studio_projects_jobs.sql` adds private creator projects, source/output asset metadata, dubbing jobs and job events. The API includes owner-scoped project/job routes. These routes require a trusted authentication integration to set `request.state.user_id`; client-supplied user ID headers are not trusted. Until sign-in is integrated, Studio routes return 401. A project must record source authorization and processing consent. A job cannot be queued until a validated source video asset exists. Video upload preparation validates metadata and creates a pending asset record, but does not transfer file bytes. Supported declared types are MP4, WebM, MOV and MKV, up to 2 GiB. A provider-neutral storage contract now defines temporary upload targets, server-side object inspection and deletion. Its default backend is disabled: no provider, credentials, upload URLs or media transfer are active. Concrete private storage, server-side media inspection and the worker are not implemented yet; no fake progress is generated.

## Current limitations

- The six demo catalogue records are fictional interface concepts.
- No authentication, streaming, media storage, dubbing or user accounts are connected.
- The database connection layer and SQL queries are implemented but have not been run against a real PostgreSQL instance in this development session.
- No database provider or paid infrastructure is selected.

## Tests

\`\`\`bash
pip install -r requirements.txt
pytest
\`\`\`

See [DATABASE.md](DATABASE.md) and [architecture](../../docs/ARCHITECTURE.md).


R2 configuration variables are documented in `.env.example`. Keep `STORAGE_BACKEND=disabled` until a private bucket and credentials have been deliberately approved and configured. The repository does not create an R2 account or bucket.
