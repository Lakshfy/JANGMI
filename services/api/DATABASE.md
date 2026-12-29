# JANGMI database foundation

The first PostgreSQL migration is in `migrations/001_catalogue_rights.sql`.
It defines languages, genres, titles, audio tracks, rights holders, licenses,
title-specific grants, territories, languages and platforms.

## Important safety behavior

- A title must be published and have a ready audio track.
- A current active license and title grant are required.
- Distribution permission, territory, language and platform must all match.
- Dub tracks additionally require explicit dubbing permission.
- Public catalogue responses must never expose contract references or private grant details.
- The SQL function `jangmi_can_play_title` fails closed when any required record is absent.

## Development seed

`migrations/dev_seed_concepts.sql` is optional and development-only. It inserts
six fictional concepts as `concept`, without licenses or ready audio tracks.
It does not make any title playable. Never run it against production.

## Apply later

No database provider or credentials have been selected. Do not paste credentials
into GitHub. When an approved PostgreSQL development database exists, apply the
schema migration first, then optionally apply the development seed. Use a
migration runner and backups before production use; do not manually edit a
production database.

The current FastAPI endpoints still use in-memory demonstration data. They
have not yet been switched to PostgreSQL. That integration is a separate step
after a database connection and migration workflow are selected.
