"""PostgreSQL persistence for private Studio records."""
from uuid import UUID, uuid4

from sqlalchemy import text

from .database import get_engine

CREATE_PROJECT = text("""
    INSERT INTO studio_projects (
        id, owner_user_id, name, source_language_code, target_language_codes,
        source_authorized, authorization_basis, processing_consent
    )
    VALUES (
        :id, :owner_user_id, :name, :source_language_code, :target_language_codes,
        :source_authorized, :authorization_basis, :processing_consent
    )
    RETURNING id, name, source_language_code, target_language_codes,
              project_status, created_at, updated_at
""")

LIST_PROJECTS = text("""
    SELECT id, name, source_language_code, target_language_codes,
           project_status, created_at, updated_at
    FROM studio_projects
    WHERE owner_user_id = :owner_user_id
    ORDER BY created_at DESC
    LIMIT 100
""")

GET_PROJECT = text("""
    SELECT id, name, source_language_code, target_language_codes,
           project_status, created_at, updated_at
    FROM studio_projects
    WHERE id = :project_id AND owner_user_id = :owner_user_id
""")

GET_READY_ASSET = text("""
    SELECT id FROM studio_assets
    WHERE id = :asset_id AND project_id = :project_id
      AND asset_role = 'source_video' AND asset_status = 'ready'
""")

CREATE_JOB = text("""
    INSERT INTO dubbing_jobs (
        id, project_id, requested_by, source_asset_id, target_language_code
    )
    SELECT :id, p.id, :requested_by, a.id, CAST(:target_language_code AS VARCHAR(12))
    FROM studio_projects p
    JOIN studio_assets a ON a.project_id = p.id
    WHERE p.id = :project_id
      AND p.owner_user_id = :owner_user_id
      AND p.source_authorized = TRUE
      AND p.processing_consent = TRUE
      AND CAST(:target_language_code AS VARCHAR(12)) = ANY(p.target_language_codes)
      AND a.id = :source_asset_id
      AND a.asset_role = 'source_video'
      AND a.asset_status = 'ready'
    RETURNING id, project_id, target_language_code, job_status,
              progress_percent, attempt_count, created_at, updated_at
""")

INSERT_JOB_EVENT = text("""
    INSERT INTO dubbing_job_events (
        id, job_id, event_type, from_status, to_status, progress_percent, safe_message
    ) VALUES (
        :id, :job_id, :event_type, :from_status, :to_status, :progress_percent, :safe_message
    )
""")

GET_JOB = text("""
    SELECT j.id, j.project_id, j.target_language_code, j.job_status,
           j.progress_percent, j.attempt_count, j.created_at, j.updated_at
    FROM dubbing_jobs j
    JOIN studio_projects p ON p.id = j.project_id
    WHERE j.id = :job_id AND p.owner_user_id = :owner_user_id
""")

CANCEL_JOB = text("""
    UPDATE dubbing_jobs j
    SET job_status = CASE
            WHEN j.job_status IN ('queued', 'validating') THEN 'cancelled'
            ELSE 'cancel_requested'
        END,
        updated_at = NOW()
    FROM studio_projects p
    WHERE j.id = :job_id
      AND p.id = j.project_id
      AND p.owner_user_id = :owner_user_id
      AND j.job_status IN (
          'queued', 'validating', 'transcribing', 'translating',
          'generating_voice', 'mixing', 'quality_check'
      )
    RETURNING j.id, j.project_id, j.target_language_code, j.job_status,
              j.progress_percent, j.attempt_count, j.created_at, j.updated_at
""")


def create_project(owner_user_id: UUID, data: dict) -> dict:
    params = {
        **data,
        "id": uuid4(),
        "owner_user_id": owner_user_id,
    }
    with get_engine().begin() as connection:
        row = connection.execute(CREATE_PROJECT, params).mappings().one()
    return dict(row)


def list_projects(owner_user_id: UUID) -> list[dict]:
    with get_engine().connect() as connection:
        rows = connection.execute(LIST_PROJECTS, {"owner_user_id": owner_user_id}).mappings().all()
    return [dict(row) for row in rows]


def get_project(project_id: UUID, owner_user_id: UUID) -> dict | None:
    with get_engine().connect() as connection:
        row = connection.execute(
            GET_PROJECT,
            {"project_id": project_id, "owner_user_id": owner_user_id},
        ).mappings().first()
    return dict(row) if row else None


def create_job(project_id: UUID, owner_user_id: UUID, data: dict) -> dict | None:
    params = {
        **data,
        "id": uuid4(),
        "project_id": project_id,
        "owner_user_id": owner_user_id,
        "requested_by": owner_user_id,
    }
    with get_engine().begin() as connection:
        row = connection.execute(CREATE_JOB, params).mappings().first()
        if row:
            connection.execute(INSERT_JOB_EVENT, {
                "id": uuid4(),
                "job_id": row["id"],
                "event_type": "created",
                "from_status": None,
                "to_status": "queued",
                "progress_percent": 0,
                "safe_message": "Dubbing job created and awaiting a worker.",
            })
    return dict(row) if row else None


def get_job(job_id: UUID, owner_user_id: UUID) -> dict | None:
    with get_engine().connect() as connection:
        row = connection.execute(
            GET_JOB,
            {"job_id": job_id, "owner_user_id": owner_user_id},
        ).mappings().first()
    return dict(row) if row else None


def cancel_job(job_id: UUID, owner_user_id: UUID) -> dict | None:
    with get_engine().begin() as connection:
        before = connection.execute(
            GET_JOB,
            {"job_id": job_id, "owner_user_id": owner_user_id},
        ).mappings().first()
        if not before:
            return None
        row = connection.execute(
            CANCEL_JOB,
            {"job_id": job_id, "owner_user_id": owner_user_id},
        ).mappings().first()
        if row:
            connection.execute(INSERT_JOB_EVENT, {
                "id": uuid4(),
                "job_id": job_id,
                "event_type": "cancel_requested",
                "from_status": before["job_status"],
                "to_status": row["job_status"],
                "progress_percent": row["progress_percent"],
                "safe_message": "Cancellation requested by project owner.",
            })
    return dict(row) if row else None


VALIDATE_LANGUAGES = text("""
    SELECT COUNT(*) = :expected_count
    FROM languages
    WHERE code = ANY(:codes)
""")


def languages_exist(codes: list[str]) -> bool:
    normalized = list(dict.fromkeys(codes))
    with get_engine().connect() as connection:
        return bool(connection.execute(
            VALIDATE_LANGUAGES,
            {"codes": normalized, "expected_count": len(normalized)},
        ).scalar_one())


CREATE_UPLOAD_ASSET = text("""
    INSERT INTO studio_assets (
        id, project_id, asset_role, original_filename, content_type,
        byte_size, asset_status
    )
    SELECT
        :id, p.id, 'source_video', :original_filename, :content_type,
        :byte_size, 'pending'
    FROM studio_projects p
    WHERE p.id = :project_id
      AND p.owner_user_id = :owner_user_id
      AND p.source_authorized = TRUE
      AND p.processing_consent = TRUE
    RETURNING id, project_id, asset_role, original_filename,
              content_type, byte_size, asset_status, created_at
""")

SET_PROJECT_UPLOAD_PENDING = text("""
    UPDATE studio_projects
    SET project_status = 'upload_pending', updated_at = NOW()
    WHERE id = :project_id AND owner_user_id = :owner_user_id
""")


def create_upload_asset(project_id: UUID, owner_user_id: UUID, data: dict) -> dict | None:
    """Create pending source metadata only; this does not transfer or validate bytes."""
    params = {
        **data,
        "id": uuid4(),
        "project_id": project_id,
        "owner_user_id": owner_user_id,
    }
    with get_engine().begin() as connection:
        row = connection.execute(CREATE_UPLOAD_ASSET, params).mappings().first()
        if row:
            connection.execute(SET_PROJECT_UPLOAD_PENDING, {
                "project_id": project_id,
                "owner_user_id": owner_user_id,
            })
    return dict(row) if row else None


GET_OWNED_ASSET = text("""
    SELECT a.id, a.project_id, a.original_filename, a.content_type,
           a.byte_size, a.storage_key, a.asset_status
    FROM studio_assets a
    JOIN studio_projects p ON p.id = a.project_id
    WHERE a.id = :asset_id AND a.project_id = :project_id
      AND p.owner_user_id = :owner_user_id
      AND a.asset_role = 'source_video'
""")

SET_ASSET_UPLOADING = text("""
    UPDATE studio_assets a
    SET storage_key = :storage_key, asset_status = 'uploading'
    FROM studio_projects p
    WHERE a.id = :asset_id
      AND a.project_id = :project_id
      AND p.id = a.project_id
      AND p.owner_user_id = :owner_user_id
      AND a.asset_status = 'pending'
    RETURNING a.id, a.project_id, a.storage_key, a.asset_status
""")

SET_ASSET_VALIDATED = text("""
    UPDATE studio_assets a
    SET storage_key = :final_storage_key, byte_size = :actual_size, asset_status = 'validated'
    FROM studio_projects p
    WHERE a.id = :asset_id
      AND a.project_id = :project_id
      AND p.id = a.project_id
      AND p.owner_user_id = :owner_user_id
      AND a.storage_key = :storage_key
      AND a.asset_status = 'uploading'
    RETURNING a.id, a.project_id, a.byte_size, a.asset_status
""")

SET_ASSET_REJECTED = text("""
    UPDATE studio_assets a
    SET asset_status = 'rejected'
    FROM studio_projects p
    WHERE a.id = :asset_id
      AND a.project_id = :project_id
      AND p.id = a.project_id
      AND p.owner_user_id = :owner_user_id
      AND a.storage_key = :storage_key
      AND a.asset_status = 'uploading'
""")


def get_owned_asset(asset_id: UUID, project_id: UUID, owner_user_id: UUID) -> dict | None:
    with get_engine().connect() as connection:
        row = connection.execute(GET_OWNED_ASSET, {
            "asset_id": asset_id,
            "project_id": project_id,
            "owner_user_id": owner_user_id,
        }).mappings().first()
    return dict(row) if row else None


def set_asset_uploading(asset_id: UUID, project_id: UUID,
                        owner_user_id: UUID, storage_key: str) -> dict | None:
    with get_engine().begin() as connection:
        row = connection.execute(SET_ASSET_UPLOADING, {
            "asset_id": asset_id,
            "project_id": project_id,
            "owner_user_id": owner_user_id,
            "storage_key": storage_key,
        }).mappings().first()
    return dict(row) if row else None


def mark_asset_validated(asset_id: UUID, project_id: UUID, owner_user_id: UUID,
                         storage_key: str, final_storage_key: str, actual_size: int) -> dict | None:
    with get_engine().begin() as connection:
        row = connection.execute(SET_ASSET_VALIDATED, {
            "asset_id": asset_id,
            "project_id": project_id,
            "owner_user_id": owner_user_id,
            "storage_key": storage_key,
            "final_storage_key": final_storage_key,
            "actual_size": actual_size,
        }).mappings().first()
    return dict(row) if row else None


def mark_asset_rejected(asset_id: UUID, project_id: UUID,
                        owner_user_id: UUID, storage_key: str) -> None:
    with get_engine().begin() as connection:
        connection.execute(SET_ASSET_REJECTED, {
            "asset_id": asset_id,
            "project_id": project_id,
            "owner_user_id": owner_user_id,
            "storage_key": storage_key,
        })
