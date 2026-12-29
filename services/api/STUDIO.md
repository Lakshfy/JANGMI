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


- `POST /api/v1/studio/projects/{project_id}/assets/prepare` — validate file metadata and create a pending source-video asset record. This does not upload bytes or issue a URL.

## Upload boundary

The current preparation endpoint accepts MP4, WebM, MOV and MKV metadata, with a maximum declared size of 2 GiB. It strips directory components from filenames and checks that the extension matches the declared media type. These checks are preliminary only: client-provided MIME type and size are untrusted until the actual file is inspected server-side.

The endpoint returns `upload_enabled: false` because private object storage and short-lived signed upload URLs have not been configured. The database record remains `pending`; it cannot be used to create a dubbing job. Do not treat a prepared asset as an uploaded or validated video.

Jobs are metadata only at this stage. No worker consumes them, no fake progress
is generated, and no output is claimed. Uploads are not enabled until private
storage, file validation and signed access are implemented.

Apply migration 001 before migration 002. No database provider is selected.


## Provider-neutral storage contract

`app/storage.py` defines the interface a private storage provider must implement:
short-lived upload target creation, server-observed object inspection, and object
deletion. The default backend raises `StorageNotConfigured` for every operation.
This is intentional: no provider credentials, bucket, signed URL, upload endpoint,
or media transfer is active. A future adapter must enforce private objects,
short expiry, object-key ownership, content/size verification and deletion.
