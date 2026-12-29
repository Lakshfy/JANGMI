-- JANGMI Studio foundation, migration 002.
-- This schema stores project/job metadata only. Media bytes stay in private object storage.

BEGIN;

CREATE TABLE app_users (
    id UUID PRIMARY KEY,
    external_subject VARCHAR(255) NOT NULL UNIQUE,
    email VARCHAR(320),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE studio_projects (
    id UUID PRIMARY KEY,
    owner_user_id UUID NOT NULL REFERENCES app_users(id),
    name VARCHAR(160) NOT NULL,
    source_language_code VARCHAR(12) REFERENCES languages(code),
    target_language_codes VARCHAR(12)[] NOT NULL DEFAULT '{}',
    project_status VARCHAR(20) NOT NULL DEFAULT 'draft'
        CHECK (project_status IN ('draft', 'upload_pending', 'ready', 'processing', 'completed', 'failed', 'archived')),
    source_authorized BOOLEAN NOT NULL DEFAULT FALSE,
    authorization_basis VARCHAR(500),
    processing_consent BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (cardinality(target_language_codes) <= 20)
);

CREATE TABLE studio_assets (
    id UUID PRIMARY KEY,
    project_id UUID NOT NULL REFERENCES studio_projects(id) ON DELETE CASCADE,
    asset_role VARCHAR(20) NOT NULL CHECK (asset_role IN ('source_video', 'source_audio', 'dubbed_output', 'subtitle_output')),
    original_filename VARCHAR(255),
    content_type VARCHAR(120),
    byte_size BIGINT CHECK (byte_size IS NULL OR byte_size >= 0),
    storage_key TEXT UNIQUE,
    asset_status VARCHAR(20) NOT NULL DEFAULT 'pending'
        CHECK (asset_status IN ('pending', 'uploading', 'quarantined', 'validated', 'rejected', 'ready', 'deleted')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE dubbing_jobs (
    id UUID PRIMARY KEY,
    project_id UUID NOT NULL REFERENCES studio_projects(id) ON DELETE CASCADE,
    requested_by UUID NOT NULL REFERENCES app_users(id),
    source_asset_id UUID REFERENCES studio_assets(id),
    target_language_code VARCHAR(12) NOT NULL REFERENCES languages(code),
    job_status VARCHAR(24) NOT NULL DEFAULT 'queued'
        CHECK (job_status IN ('queued', 'validating', 'transcribing', 'translating', 'generating_voice', 'mixing', 'quality_check', 'completed', 'failed', 'cancel_requested', 'cancelled')),
    progress_percent SMALLINT NOT NULL DEFAULT 0 CHECK (progress_percent BETWEEN 0 AND 100),
    error_code VARCHAR(80),
    error_message TEXT,
    attempt_count SMALLINT NOT NULL DEFAULT 0 CHECK (attempt_count >= 0),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    started_at TIMESTAMPTZ,
    completed_at TIMESTAMPTZ,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE dubbing_job_events (
    id UUID PRIMARY KEY,
    job_id UUID NOT NULL REFERENCES dubbing_jobs(id) ON DELETE CASCADE,
    event_type VARCHAR(60) NOT NULL,
    from_status VARCHAR(24),
    to_status VARCHAR(24),
    progress_percent SMALLINT CHECK (progress_percent IS NULL OR progress_percent BETWEEN 0 AND 100),
    safe_message VARCHAR(500),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_studio_projects_owner_created ON studio_projects(owner_user_id, created_at DESC);
CREATE INDEX idx_studio_assets_project ON studio_assets(project_id);
CREATE INDEX idx_dubbing_jobs_project_created ON dubbing_jobs(project_id, created_at DESC);
CREATE INDEX idx_dubbing_jobs_status_created ON dubbing_jobs(job_status, created_at);

COMMIT;
