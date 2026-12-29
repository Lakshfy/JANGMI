"""JANGMI API — demo and optional PostgreSQL catalogue modes."""
import os
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .catalogue import CATALOGUE, public_title
from .database import check_database, database_configured
from . import repository

app = FastAPI(
    title="JANGMI API",
    version="0.2.0",
    description=(
        "Catalogue metadata API. Demo mode uses fictional concepts; "
        "PostgreSQL mode reads persisted metadata. Playback is not enabled."
    ),
)

origins = [
    origin.strip()
    for origin in os.getenv("JANGMI_CORS_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type", "X-Request-ID"],
)


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.get("/health", tags=["system"])
def health():
    if not database_configured():
        return {
            "status": "ok",
            "service": "jangmi-api",
            "version": app.version,
            "catalogue_mode": "demo",
            "database": "not_configured",
        }
    try:
        check_database()
    except Exception:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unavailable",
                "service": "jangmi-api",
                "version": app.version,
                "catalogue_mode": "database",
                "database": "unavailable",
            },
        )
    return {
        "status": "ok",
        "service": "jangmi-api",
        "version": app.version,
        "catalogue_mode": "database",
        "database": "connected",
    }


@app.get("/api/v1/catalogue", tags=["catalogue"])
def list_catalogue(
    search: str | None = Query(default=None, max_length=100),
    genre: str | None = Query(default=None, max_length=50),
    language: str | None = Query(default=None, max_length=50),
):
    """List public metadata only; this endpoint does not grant playback."""
    if database_configured():
        try:
            items = repository.list_titles(search=search, genre=genre, language=language)
        except Exception:
            raise HTTPException(status_code=503, detail="Catalogue database unavailable")
        return {
            "items": items,
            "total": len(items),
            "catalogue_mode": "database",
            "playback_enabled": False,
        }

    items = [public_title(item) for item in CATALOGUE]
    if search:
        term = search.casefold()
        items = [
            item for item in items
            if term in item["name"].casefold()
            or term in item["description"].casefold()
            or term in item["synopsis"].casefold()
        ]
    if genre:
        items = [item for item in items if item["type"].casefold() == genre.casefold()]
    if language:
        items = [
            item for item in items
            if language.casefold() in {value.casefold() for value in item["audio_languages"]}
        ]
    return {
        "items": items,
        "total": len(items),
        "catalogue_mode": "demo",
        "playback_enabled": False,
    }


@app.get("/api/v1/catalogue/{slug}", tags=["catalogue"])
def get_catalogue_title(slug: str):
    """Get public title metadata. It does not authorize or start playback."""
    if database_configured():
        try:
            title = repository.get_title(slug)
        except Exception:
            raise HTTPException(status_code=503, detail="Catalogue database unavailable")
        if title is None:
            raise HTTPException(status_code=404, detail="Catalogue title not found")
        return title

    title = next((item for item in CATALOGUE if item["slug"] == slug), None)
    if title is None:
        raise HTTPException(status_code=404, detail="Catalogue title not found")
    return public_title(title)


# Private Studio API. Authentication is intentionally fail-closed until a
# trusted identity provider sets request.state.user_id.
from uuid import UUID
from fastapi import Depends
from .auth import require_user_id
from . import studio_repository
from .studio_schemas import ProjectCreate, JobCreate


def require_database():
    if not database_configured():
        raise HTTPException(status_code=503, detail="Studio database is not configured")


@app.post("/api/v1/studio/projects", tags=["studio"], status_code=201)
def create_studio_project(payload: ProjectCreate, user_id: UUID = Depends(require_user_id)):
    require_database()
    if payload.source_authorized is not True:
        raise HTTPException(status_code=422, detail="You must confirm authorization to process this source")
    if payload.processing_consent is not True:
        raise HTTPException(status_code=422, detail="Processing consent is required")
    targets = list(dict.fromkeys(payload.target_language_codes))
    if payload.source_language_code in targets:
        raise HTTPException(status_code=422, detail="Target languages must differ from the source language")
    try:
        if not studio_repository.languages_exist([payload.source_language_code, *targets]):
            raise HTTPException(status_code=422, detail="One or more language codes are not supported")
        data = payload.model_dump()
        data["target_language_codes"] = targets
        return studio_repository.create_project(user_id, data)
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")


@app.get("/api/v1/studio/projects", tags=["studio"])
def list_studio_projects(user_id: UUID = Depends(require_user_id)):
    require_database()
    try:
        items = studio_repository.list_projects(user_id)
        return {"items": items, "total": len(items)}
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")


@app.get("/api/v1/studio/projects/{project_id}", tags=["studio"])
def get_studio_project(project_id: UUID, user_id: UUID = Depends(require_user_id)):
    require_database()
    try:
        project = studio_repository.get_project(project_id, user_id)
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@app.post("/api/v1/studio/projects/{project_id}/jobs", tags=["studio"], status_code=201)
def create_studio_job(
    project_id: UUID,
    payload: JobCreate,
    user_id: UUID = Depends(require_user_id),
):
    require_database()
    try:
        project = studio_repository.get_project(project_id, user_id)
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found")
        if payload.target_language_code not in project["target_language_codes"]:
            raise HTTPException(status_code=422, detail="Language was not selected for this project")
        job = studio_repository.create_job(
            project_id,
            user_id,
            {
                "target_language_code": payload.target_language_code,
                "source_asset_id": payload.source_asset_id,
            },
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")
    if job is None:
        raise HTTPException(
            status_code=409,
            detail="A validated source video is required before creating a dubbing job",
        )
    return job


@app.get("/api/v1/studio/jobs/{job_id}", tags=["studio"])
def get_studio_job(job_id: UUID, user_id: UUID = Depends(require_user_id)):
    require_database()
    try:
        job = studio_repository.get_job(job_id, user_id)
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@app.post("/api/v1/studio/jobs/{job_id}/cancel", tags=["studio"])
def cancel_studio_job(job_id: UUID, user_id: UUID = Depends(require_user_id)):
    require_database()
    try:
        job = studio_repository.cancel_job(job_id, user_id)
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")
    if job is None:
        raise HTTPException(status_code=409, detail="Job cannot be cancelled")
    return job


from .asset_schemas import UploadPrepare


@app.post("/api/v1/studio/projects/{project_id}/assets/prepare", tags=["studio"], status_code=201)
def prepare_studio_video_asset(
    project_id: UUID,
    payload: UploadPrepare,
    user_id: UUID = Depends(require_user_id),
):
    """Create a private upload record; no bytes or public URL are accepted here."""
    require_database()
    try:
        project = studio_repository.get_project(project_id, user_id)
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found")
        asset = studio_repository.create_upload_asset(
            project_id,
            user_id,
            {
                "original_filename": payload.filename,
                "content_type": payload.content_type,
                "byte_size": payload.byte_size,
            },
        )
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=503, detail="Studio database unavailable")
    if asset is None:
        raise HTTPException(
            status_code=409,
            detail="Project must have source authorization and processing consent",
        )
    return {
        **asset,
        "upload_enabled": False,
        "message": "Upload storage is not connected yet. This creates metadata only; no video has been transferred.",
    }


# Private object-storage upload flow. The backend remains disabled by default.
from .storage import (
    get_storage_backend,
    StorageNotConfigured,
    StorageObjectInvalid,
)


@app.post(
    "/api/v1/studio/projects/{project_id}/assets/{asset_id}/upload-target",
    tags=["studio"],
)
def create_studio_upload_target(
    project_id: UUID,
    asset_id: UUID,
    user_id: UUID = Depends(require_user_id),
):
    """Issue a short-lived, exact-size signed upload for an owned pending asset."""
    require_database()
    try:
        asset = studio_repository.get_owned_asset(asset_id, project_id, user_id)
        if asset is None:
            raise HTTPException(status_code=404, detail="Asset not found")
        if asset["asset_status"] != "pending":
            raise HTTPException(status_code=409, detail="Asset is not awaiting upload")
        backend = get_storage_backend()
        storage_key = f"studio/{user_id}/{project_id}/{asset_id}/{uuid4().hex}"
        target = backend.create_upload_target(
            key=storage_key,
            content_type=asset["content_type"],
            max_bytes=asset["byte_size"],
            expires_in_seconds=900,
        )
        updated = studio_repository.set_asset_uploading(
            asset_id, project_id, user_id, storage_key
        )
        if updated is None:
            raise HTTPException(status_code=409, detail="Asset upload state changed; prepare a new upload")
        return {
            "asset_id": str(asset_id),
            "upload_url": target.url,
            "method": target.method,
            "headers": dict(target.headers),
            "expires_at": target.expires_at.isoformat(),
            "upload_enabled": True,
        }
    except HTTPException:
        raise
    except StorageNotConfigured:
        raise HTTPException(status_code=503, detail="Private media storage is not configured")
    except Exception:
        raise HTTPException(status_code=503, detail="Could not prepare private upload")


@app.post(
    "/api/v1/studio/projects/{project_id}/assets/{asset_id}/complete",
    tags=["studio"],
)
def complete_studio_upload(
    project_id: UUID,
    asset_id: UUID,
    user_id: UUID = Depends(require_user_id),
):
    """Inspect stored bytes and quarantine from jobs until full media probing."""
    require_database()
    try:
        asset = studio_repository.get_owned_asset(asset_id, project_id, user_id)
        if asset is None:
            raise HTTPException(status_code=404, detail="Asset not found")
        if asset["asset_status"] != "uploading" or not asset["storage_key"]:
            raise HTTPException(status_code=409, detail="Asset has no active upload")
        backend = get_storage_backend()
        stored = backend.inspect_object(key=asset["storage_key"])
        if stored is None:
            raise HTTPException(status_code=409, detail="Uploaded object was not found")
        if stored.byte_size != asset["byte_size"] or stored.content_type != asset["content_type"]:
            backend.delete_object(key=asset["storage_key"])
            studio_repository.mark_asset_rejected(
                asset_id, project_id, user_id, asset["storage_key"]
            )
            raise HTTPException(status_code=422, detail="Uploaded file size or type does not match its declaration")
        final_storage_key = f"studio/{user_id}/{project_id}/{asset_id}/verified-{uuid4().hex}"
        backend.promote_object(
            source_key=asset["storage_key"],
            destination_key=final_storage_key,
        )
        validated = studio_repository.mark_asset_validated(
            asset_id, project_id, user_id, asset["storage_key"],
            final_storage_key, stored.byte_size
        )
        if validated is None:
            backend.delete_object(key=final_storage_key)
            raise HTTPException(status_code=409, detail="Asset state changed during verification")
        try:
            backend.delete_object(key=asset["storage_key"])
        except Exception:
            # The database now points only to the immutable verified copy.
            # A later lifecycle cleanup can remove an orphaned temporary object.
            pass
        return {
            **validated,
            "full_media_validation_pending": True,
            "message": "File size, declared media type and container signature passed preliminary checks. Full media probing is still required before processing.",
        }
    except HTTPException:
        raise
    except StorageNotConfigured:
        raise HTTPException(status_code=503, detail="Private media storage is not configured")
    except StorageObjectInvalid:
        try:
            if "asset" in locals() and asset and asset.get("storage_key"):
                backend.delete_object(key=asset["storage_key"])
                studio_repository.mark_asset_rejected(
                    asset_id, project_id, user_id, asset["storage_key"]
                )
        except Exception:
            pass
        raise HTTPException(status_code=422, detail="Uploaded bytes do not match a supported video container")
    except Exception:
        raise HTTPException(status_code=503, detail="Could not verify uploaded media")
