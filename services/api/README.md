# JANGMI API

Python + FastAPI service. This first implementation is an in-memory foundation only.

## Run locally

From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

On Windows, activate with `.venv\\Scripts\\activate`. Open `/docs` for the interactive API documentation and `/health` for the health check.

## Endpoints

- `GET /health` — service health and version.
- `GET /api/v1/catalogue` — public catalogue metadata. Optional query parameters: `search`, `genre`, `language`.
- `GET /api/v1/catalogue/{slug}` — one public title record.

## Database foundation

- PostgreSQL schema: `migrations/001_catalogue_rights.sql`.
- Optional fictional development seed: `migrations/dev_seed_concepts.sql` (never run in production).
- Schema includes titles, languages, audio tracks, rights holders, licenses, title grants, territories, permitted languages and platforms.
- The SQL playback function `jangmi_can_play_title` fails closed unless the title, ready track, active license/grant, date window, territory, language and platform all match. Dub tracks require explicit dubbing permission.
- See [DATABASE.md](DATABASE.md) for the data model and safe migration notes.

## Current limitations

- The six catalogue records are fictional interface concepts copied from the Watch prototype.
- No database, authentication, streaming, media storage, dubbing or user accounts are connected.
- Concept records are not playable. The rights helper fails closed unless a title has an explicit, current distribution grant covering territory, audio language and platform.
- Contract details are never returned by public catalogue endpoints.
- CORS defaults to `http://localhost:3000`; set `JANGMI_CORS_ORIGINS` to an explicit comma-separated allowlist for the frontend environment.
- No paid provider or infrastructure is selected.

## Tests

```bash
pip install -r requirements.txt
pytest
```

See [architecture](../../docs/ARCHITECTURE.md) for the system design.
