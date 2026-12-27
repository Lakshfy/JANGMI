# JANGMI Shared Contracts

This package will hold versioned API schemas and shared client types. The FastAPI OpenAPI schema should be the source of truth for HTTP contracts; generated TypeScript types should be reproducible and checked for drift.

Rules:
- Version public API changes deliberately.
- Validate request and response shapes at service boundaries.
- Never put secrets, private media URLs or authorization decisions in shared client types.
- Keep contract changes backward-compatible where practical and document breaking changes.

No contract code has been added yet. See [architecture](../../docs/ARCHITECTURE.md).
