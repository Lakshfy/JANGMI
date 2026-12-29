"""Read-only PostgreSQL catalogue repository.

The repository returns public metadata only. It never returns license or
contract records, and it does not authorize playback.
"""
from sqlalchemy import text

from .database import get_engine

LIST_SQL = text("""
    SELECT
        t.id::text AS id,
        t.slug,
        t.title_name AS name,
        t.content_type AS type,
        original_language.name AS original_language,
        COALESCE(t.synopsis, '') AS description,
        COALESCE(t.synopsis, '') AS synopsis,
        t.lifecycle_status AS status,
        COALESCE((
            SELECT json_agg(DISTINCT all_languages.name)
            FROM title_audio_tracks tracks
            JOIN languages all_languages
              ON all_languages.code = tracks.language_code
            WHERE tracks.title_id = t.id
        ), '[]'::json) AS audio_languages,
        COALESCE((
            SELECT json_agg(DISTINCT ready_languages.name)
            FROM title_audio_tracks ready_tracks
            JOIN languages ready_languages
              ON ready_languages.code = ready_tracks.language_code
            WHERE ready_tracks.title_id = t.id
              AND ready_tracks.track_status = 'ready'
        ), '[]'::json) AS ready_audio_languages
    FROM titles t
    JOIN languages original_language
      ON original_language.code = t.original_language_code
    WHERE t.lifecycle_status IN ('concept', 'published')
      AND (
        CAST(:search AS TEXT) IS NULL
        OR t.title_name ILIKE CAST(:search_pattern AS TEXT)
        OR COALESCE(t.synopsis, '') ILIKE :search_pattern
      )
      AND (
        CAST(:genre AS TEXT) IS NULL
        OR EXISTS (
            SELECT 1
            FROM title_genres tg
            JOIN genres g ON g.id = tg.genre_id
            WHERE tg.title_id = t.id AND LOWER(g.name) = LOWER(:genre)
        )
        OR LOWER(t.content_type) = LOWER(:genre)
      )
      AND (
        CAST(:language AS TEXT) IS NULL
        OR EXISTS (
            SELECT 1
            FROM title_audio_tracks language_tracks
            JOIN languages language_names
              ON language_names.code = language_tracks.language_code
            WHERE language_tracks.title_id = t.id
              AND LOWER(language_names.name) = LOWER(:language)
        )
      )
    ORDER BY t.title_name
""")

DETAIL_SQL = text("""
    SELECT
        t.id::text AS id,
        t.slug,
        t.title_name AS name,
        t.content_type AS type,
        original_language.name AS original_language,
        COALESCE(t.synopsis, '') AS description,
        COALESCE(t.synopsis, '') AS synopsis,
        t.lifecycle_status AS status,
        COALESCE((
            SELECT json_agg(DISTINCT all_languages.name)
            FROM title_audio_tracks tracks
            JOIN languages all_languages
              ON all_languages.code = tracks.language_code
            WHERE tracks.title_id = t.id
        ), '[]'::json) AS audio_languages,
        COALESCE((
            SELECT json_agg(DISTINCT ready_languages.name)
            FROM title_audio_tracks ready_tracks
            JOIN languages ready_languages
              ON ready_languages.code = ready_tracks.language_code
            WHERE ready_tracks.title_id = t.id
              AND ready_tracks.track_status = 'ready'
        ), '[]'::json) AS ready_audio_languages
    FROM titles t
    JOIN languages original_language
      ON original_language.code = t.original_language_code
    WHERE t.slug = :slug
      AND t.lifecycle_status IN ('concept', 'published')
""")

def list_titles(*, search: str | None, genre: str | None, language: str | None) -> list[dict]:
    params = {
        "search": search,
        "search_pattern": f"%{search}%" if search else None,
        "genre": genre,
        "language": language,
    }
    with get_engine().connect() as connection:
        rows = connection.execute(LIST_SQL, params).mappings().all()
    return [dict(row) for row in rows]


def get_title(slug: str) -> dict | None:
    with get_engine().connect() as connection:
        row = connection.execute(DETAIL_SQL, {"slug": slug}).mappings().first()
    return dict(row) if row else None
