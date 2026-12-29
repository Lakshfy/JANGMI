-- JANGMI PostgreSQL schema, migration 001.
-- Apply only to a development database until migrations/backups are operational.
-- No production credentials or provider assumptions belong in this file.

BEGIN;

CREATE TABLE languages (
    code VARCHAR(12) PRIMARY KEY,
    name VARCHAR(80) NOT NULL UNIQUE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE genres (
    id UUID PRIMARY KEY,
    slug VARCHAR(60) NOT NULL UNIQUE,
    name VARCHAR(80) NOT NULL UNIQUE
);

CREATE TABLE rights_holders (
    id UUID PRIMARY KEY,
    legal_name VARCHAR(240) NOT NULL,
    display_name VARCHAR(160),
    contact_reference VARCHAR(240),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE licenses (
    id UUID PRIMARY KEY,
    rights_holder_id UUID NOT NULL REFERENCES rights_holders(id),
    internal_reference VARCHAR(160) NOT NULL UNIQUE,
    contract_reference VARCHAR(500),
    status VARCHAR(20) NOT NULL DEFAULT 'draft'
        CHECK (status IN ('draft', 'review', 'active', 'expired', 'terminated')),
    valid_from DATE,
    valid_until DATE,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (valid_until IS NULL OR valid_from IS NULL OR valid_until >= valid_from)
);

CREATE TABLE titles (
    id UUID PRIMARY KEY,
    slug VARCHAR(180) NOT NULL UNIQUE,
    title_name VARCHAR(240) NOT NULL,
    content_type VARCHAR(30) NOT NULL
        CHECK (content_type IN ('movie', 'series', 'episode', 'documentary', 'short', 'other')),
    original_language_code VARCHAR(12) NOT NULL REFERENCES languages(code),
    synopsis TEXT,
    release_year SMALLINT CHECK (release_year IS NULL OR release_year BETWEEN 1888 AND 2200),
    lifecycle_status VARCHAR(20) NOT NULL DEFAULT 'draft'
        CHECK (lifecycle_status IN ('concept', 'draft', 'review', 'published', 'archived')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE title_genres (
    title_id UUID NOT NULL REFERENCES titles(id) ON DELETE CASCADE,
    genre_id UUID NOT NULL REFERENCES genres(id),
    PRIMARY KEY (title_id, genre_id)
);

CREATE TABLE title_audio_tracks (
    id UUID PRIMARY KEY,
    title_id UUID NOT NULL REFERENCES titles(id) ON DELETE CASCADE,
    language_code VARCHAR(12) NOT NULL REFERENCES languages(code),
    track_kind VARCHAR(16) NOT NULL CHECK (track_kind IN ('original', 'dub')),
    track_status VARCHAR(16) NOT NULL DEFAULT 'planned'
        CHECK (track_status IN ('planned', 'processing', 'ready', 'disabled')),
    media_asset_id UUID,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (title_id, language_code),
    CHECK (
        (track_kind = 'original' AND track_status IN ('planned', 'ready', 'disabled'))
        OR track_kind = 'dub'
    )
);

CREATE TABLE license_title_grants (
    id UUID PRIMARY KEY,
    license_id UUID NOT NULL REFERENCES licenses(id),
    title_id UUID NOT NULL REFERENCES titles(id),
    distribution_allowed BOOLEAN NOT NULL DEFAULT FALSE,
    dubbing_allowed BOOLEAN NOT NULL DEFAULT FALSE,
    valid_from DATE NOT NULL,
    valid_until DATE NOT NULL,
    grant_status VARCHAR(16) NOT NULL DEFAULT 'draft'
        CHECK (grant_status IN ('draft', 'active', 'suspended', 'revoked', 'expired')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CHECK (valid_until >= valid_from),
    UNIQUE (license_id, title_id, valid_from)
);

CREATE TABLE grant_territories (
    grant_id UUID NOT NULL REFERENCES license_title_grants(id) ON DELETE CASCADE,
    territory_code CHAR(2) NOT NULL,
    PRIMARY KEY (grant_id, territory_code)
);

CREATE TABLE grant_languages (
    grant_id UUID NOT NULL REFERENCES license_title_grants(id) ON DELETE CASCADE,
    language_code VARCHAR(12) NOT NULL REFERENCES languages(code),
    PRIMARY KEY (grant_id, language_code)
);

CREATE TABLE grant_platforms (
    grant_id UUID NOT NULL REFERENCES license_title_grants(id) ON DELETE CASCADE,
    platform_code VARCHAR(60) NOT NULL,
    PRIMARY KEY (grant_id, platform_code)
);

CREATE INDEX idx_titles_status_name ON titles(lifecycle_status, title_name);
CREATE INDEX idx_audio_tracks_title_status ON title_audio_tracks(title_id, track_status);
CREATE INDEX idx_grants_title_status_dates
    ON license_title_grants(title_id, grant_status, valid_from, valid_until);
CREATE INDEX idx_licenses_status_dates ON licenses(status, valid_from, valid_until);

-- Fail-closed playback policy. A playable track needs:
-- a published title, ready media track, active license and grant,
-- valid dates, distribution permission, territory and platform coverage.
-- Dub tracks additionally require explicit dubbing permission.
CREATE FUNCTION jangmi_can_play_title(
    p_title_id UUID,
    p_territory CHAR(2),
    p_language_code VARCHAR(12),
    p_platform_code VARCHAR(60),
    p_at TIMESTAMPTZ DEFAULT NOW()
) RETURNS BOOLEAN
LANGUAGE SQL
STABLE
AS $$
    SELECT EXISTS (
        SELECT 1
        FROM titles t
        JOIN title_audio_tracks at
          ON at.title_id = t.id
         AND at.language_code = p_language_code
         AND at.track_status = 'ready'
        JOIN license_title_grants g
          ON g.title_id = t.id
         AND g.grant_status = 'active'
         AND g.distribution_allowed = TRUE
         AND (
             (at.track_kind = 'original' AND at.language_code = t.original_language_code)
             OR (
                 at.track_kind = 'dub'
                 AND at.language_code <> t.original_language_code
                 AND g.dubbing_allowed = TRUE
             )
         )
         AND p_at::date BETWEEN g.valid_from AND g.valid_until
        JOIN licenses l
          ON l.id = g.license_id
         AND l.status = 'active'
         AND (l.valid_from IS NULL OR p_at::date >= l.valid_from)
         AND (l.valid_until IS NULL OR p_at::date <= l.valid_until)
        JOIN grant_territories gt
          ON gt.grant_id = g.id
         AND gt.territory_code = p_territory
        JOIN grant_languages gl
          ON gl.grant_id = g.id
         AND gl.language_code = p_language_code
        JOIN grant_platforms gp
          ON gp.grant_id = g.id
         AND gp.platform_code = p_platform_code
        WHERE t.id = p_title_id
          AND t.lifecycle_status = 'published'
    );
$$;

COMMIT;
