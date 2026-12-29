# JANGMI Studio backend

Migration `migrations/002_studio_projects_jobs.sql` adds creator identity references,
private Studio projects, source/output asset metadata, dubbing jobs and job events.

## Security boundary

Studio records are always scoped to an authenticated internal user ID. The API
expects a trusted authentication integration to set `request.state.user_id`.
It deliberately does not trust a user ID supplied in a request header or body.
Until the identity provider/middleware is connected, Studio endpoints return
401 rather than exposing project data.

Projects require the creator to confirm they have rights to process the source
and consent to processing. This confirmation is recorded as an assertion; it is
not a substitute for rights review or voice consent where recognizable voices
are reproduced.

## API routes

- `POST /api/v1/studio/projects` — create a project.
- `GET /api/v1/studio/projects` — list the signed-in user's projects.
- `GET /api/v1/studio/projects/{project_id}` — get an owned project.
- `POST /api/v1/studio/projects/{project_id}/jobs` — queue a target-language job only after a validated source video asset exists.
- `GET /api/v1/studio/jobs/{job_id}` — inspect an owned job.
- `POST /api/v1/studio/jobs/{job_id}/cancel` — request cancellation.

Jobs are metadata only at this stage. No worker consumes them, no fake progress
is generated, and no output is claimed. Uploads are not enabled until private
storage, file validation and signed access are implemented.

Apply migration 001 before migration 002. No database provider is selected.
