# JANGMI Media Worker

Planned implementation: Python background worker.

Responsibilities: asynchronous media validation, speech processing, translation, authorized voice generation, audio mixing, quality checks, export and cleanup.

Current API/database foundation: Studio projects and dubbing job records are defined in `services/api/migrations/002_studio_projects_jobs.sql`. The API can create and track project/job metadata after trusted authentication is integrated. There is not yet a worker consumer, queue, upload pipeline or media processor. Jobs must not be marked complete or shown with fabricated progress.

Requirements:
- Never perform long-running media processing inside a web request.
- Use durable job states, retries, cancellation, idempotency and structured errors.
- Record processing time and cost per job.
- Process only media the requester is authorized to use.
- Keep source and output assets private; use short-lived authorized access.
- Delete temporary data according to retention rules.
- No paid compute or model provider without explicit founder approval.

No worker runtime or queue has been selected yet. See [architecture](../../docs/ARCHITECTURE.md).
