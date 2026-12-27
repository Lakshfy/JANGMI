# JANGMI API

Planned implementation: Python + FastAPI.

Responsibilities: identity integration, server-side authorization, catalogue and rights metadata, Studio projects, dubbing job lifecycle, voice-consent records, privacy requests and API contracts.

Requirements:
- Validate configuration at startup; fail safely when required secrets are missing.
- Use PostgreSQL migrations for persistent data.
- Enforce ownership, role, territory and rights checks server-side on every protected operation.
- Return structured errors and request IDs.
- Keep media bytes in private object storage, not in API responses or the database.
- Never commit secrets or production credentials.

No API runtime has been added yet. See [architecture](../../docs/ARCHITECTURE.md).
