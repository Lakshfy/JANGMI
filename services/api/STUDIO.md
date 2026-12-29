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


## Cloudflare R2 adapter (not activated)

The S3-compatible adapter in `app/storage.py` supports Cloudflare R2 using
short-lived (15-minute) signed PUT URLs. The signed request binds the declared
content type and exact declared byte size. The object is written directly to
the private bucket, not proxied through the API.

Upload flow:
1. Prepare a source asset as before.
2. Request `POST /api/v1/studio/projects/{project_id}/assets/{asset_id}/upload-target`.
3. Upload the bytes with the returned PUT URL and exact returned headers.
4. Call `POST /api/v1/studio/projects/{project_id}/assets/{asset_id}/complete`.
5. The API reads object metadata and the first bytes from storage, verifies the
   exact size, declared content type and MP4/MOV or EBML container signature.
   It then copies the verified object to a new immutable key and removes the
   temporary upload key, preventing a still-valid upload URL from replacing
   the verified object.

This is preliminary container verification, not a full media safety scan.
The asset becomes `validated`, not `ready`; a future worker must run full
media probing (for example, ffprobe), duration/stream checks and malware
controls before changing it to `ready`. Dubbing jobs continue to require
`ready` assets.

For a real R2 bucket, configure it as private and set bucket CORS to allow only
the deployed JANGMI web origin, PUT, and the Content-Type request header.
Do not enable public bucket access or a public custom domain for source files.
Set `STORAGE_BACKEND=r2` and the four R2 environment secrets only after
the account, bucket, region/data location and budget are approved. No bucket,
credentials or billing are created by this repository change.


## Full media validation worker foundation

`app/media_validation.py` adds a worker-side ffprobe validation function.
It inspects the actual quarantined file on a trusted local worker path; it
does not trust filename extensions or browser-supplied metadata. It enforces
the 2 GiB file limit, a four-hour duration limit, a maximum 7680×4320 video
resolution, and requires at least one video and one audio stream with codec
metadata. It invokes ffprobe without a shell and applies a 30-second timeout.

The function returns observed duration, dimensions and codecs for later
persistence and processing decisions. Unit tests mock ffprobe output and cover
malformed media, missing streams, oversized duration/resolution, missing files
and timeouts. The worker image must install a maintained FFmpeg/ffprobe build
before this function can run in deployment.

This is validation groundwork only: no worker downloads R2 objects, scans for
malware, persists probe metadata, or changes an asset to `ready` yet. The
upload completion endpoint still leaves assets in `validated`, and dubbing
jobs still require `ready` assets.
