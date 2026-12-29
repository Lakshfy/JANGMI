import os

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.catalogue import CATALOGUE, is_playback_allowed

client = TestClient(app)


@pytest.fixture(autouse=True)
def default_to_demo_mode(monkeypatch):
    """Keep unit tests isolated; the integration test opts into PostgreSQL."""
    monkeypatch.delenv("DATABASE_URL", raising=False)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.headers.get("x-request-id")


def test_catalogue_lists_concepts_as_metadata_only():
    response = client.get("/api/v1/catalogue")
    assert response.status_code == 200
    payload = response.json()
    assert payload["total"] == 6
    assert payload["catalogue_mode"] == "demo"
    assert all(item["status"] == "concept" for item in payload["items"])
    assert all("rights" not in item for item in payload["items"])


def test_catalogue_filters_by_language_and_genre():
    response = client.get("/api/v1/catalogue", params={"language": "Kannada", "genre": "Animation"})
    assert response.status_code == 200
    items = response.json()["items"]
    assert len(items) == 1
    assert items[0]["slug"] == "little-big-worlds"


def test_catalogue_title_and_missing_title():
    assert client.get("/api/v1/catalogue/neon-seoul").status_code == 200
    assert client.get("/api/v1/catalogue/not-a-title").status_code == 404


def test_concept_never_passes_playback_rights_gate():
    concept = CATALOGUE[0]
    assert is_playback_allowed(
        concept,
        territory="IN",
        audio_language="Hindi",
        platform="jangmi-watch",
    ) is False



def test_translated_audio_requires_explicit_dubbing_rights():
    from copy import deepcopy
    from datetime import date

    licensed = deepcopy(CATALOGUE[0])
    licensed["status"] = "published"
    licensed["rights"] = {
        "distribution_allowed": True,
        "dubbing_allowed": False,
        "territories": ["IN"],
        "audio_languages": ["Hindi", "English"],
        "dub_languages": ["English"],
        "platforms": ["jangmi-watch"],
        "start_date": "2026-01-01",
        "end_date": "2027-12-31",
    }
    # The original Hindi audio is allowed without dubbing permission.
    assert is_playback_allowed(
        licensed, territory="IN", audio_language="Hindi",
        platform="jangmi-watch", today=date(2026, 12, 29)
    ) is True
    # English is dubbed audio here, so explicit dubbing permission is required.
    assert is_playback_allowed(
        licensed, territory="IN", audio_language="English",
        platform="jangmi-watch", today=date(2026, 12, 29)
    ) is False

    licensed["rights"]["dubbing_allowed"] = True
    assert is_playback_allowed(
        licensed, territory="IN", audio_language="English",
        platform="jangmi-watch", today=date(2026, 12, 29)
    ) is True



def test_health_identifies_demo_mode():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["catalogue_mode"] == "demo"
    assert response.json()["database"] == "not_configured"


def test_configured_database_failure_is_not_hidden(monkeypatch):
    import app.main as api_main

    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://placeholder")
    monkeypatch.setattr(api_main, "check_database", lambda: (_ for _ in ()).throw(RuntimeError()))
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json()["catalogue_mode"] == "database"
    assert response.json()["database"] == "unavailable"


def test_database_catalogue_repository_is_used_when_configured(monkeypatch):
    import app.main as api_main

    monkeypatch.setenv("DATABASE_URL", "postgresql+psycopg://placeholder")
    expected = [{"slug": "persisted-title", "name": "Persisted title"}]
    monkeypatch.setattr(api_main.repository, "list_titles", lambda **kwargs: expected)
    response = client.get("/api/v1/catalogue", params={"language": "Hindi"})
    assert response.status_code == 200
    assert response.json()["catalogue_mode"] == "database"
    assert response.json()["items"] == expected



def test_postgres_repository_reads_seeded_demo_rows(monkeypatch):
    from app.repository import list_titles, get_title

    test_database_url = os.getenv("JANGMI_TEST_DATABASE_URL")
    if os.getenv("JANGMI_TEST_DATABASE") != "1" or not test_database_url:
        pytest.skip("PostgreSQL integration test runs in the API CI workflow")
    monkeypatch.setenv("DATABASE_URL", test_database_url)

    items = list_titles(search=None, genre=None, language=None)
    assert len(items) == 6
    assert all(item["status"] == "concept" for item in items)
    assert all(item["ready_audio_languages"] == [] for item in items)
    monsoon = next(item for item in items if item["slug"] == "beyond-the-monsoon")
    assert "Hindi" in monsoon["audio_languages"]
    assert "English" in monsoon["audio_languages"]
    assert get_title("neon-seoul")["name"] == "Neon Seoul"


def test_studio_routes_reject_anonymous_users():
    response = client.get("/api/v1/studio/projects")
    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required"


def test_studio_does_not_trust_client_supplied_user_id():
    response = client.get(
        "/api/v1/studio/projects",
        headers={"X-User-ID": "20000000-0000-4000-8000-000000000001"},
    )
    assert response.status_code == 401


def test_studio_project_requires_authorization_confirmation(monkeypatch):
    from uuid import UUID
    import app.main as api_main
    from app.auth import require_user_id

    monkeypatch.setattr(api_main, "database_configured", lambda: True)
    api_main.app.dependency_overrides[require_user_id] = lambda: UUID(
        "40000000-0000-4000-8000-000000000001"
    )
    try:
        response = client.post(
            "/api/v1/studio/projects",
            json={
                "name": "My film",
                "source_language_code": "en",
                "target_language_codes": ["hi"],
                "source_authorized": False,
                "authorization_basis": "I have permission to process this video.",
                "processing_consent": True,
            },
        )
    finally:
        api_main.app.dependency_overrides.clear()
    assert response.status_code == 422


def test_studio_project_persistence_is_owner_scoped_in_postgres(monkeypatch):
    from uuid import UUID, uuid4
    from sqlalchemy import text
    from app.database import get_engine
    from app.studio_repository import create_project, list_projects, create_job

    test_database_url = os.getenv("JANGMI_TEST_DATABASE_URL")
    if os.getenv("JANGMI_TEST_DATABASE") != "1" or not test_database_url:
        pytest.skip("Studio PostgreSQL integration test runs in CI")
    monkeypatch.setenv("DATABASE_URL", test_database_url)

    owner = UUID("40000000-0000-4000-8000-000000000001")
    other = UUID("40000000-0000-4000-8000-000000000002")
    with get_engine().begin() as connection:
        connection.execute(text("""
            INSERT INTO app_users (id, external_subject, email)
            VALUES (:id, :subject, :email)
            ON CONFLICT (id) DO NOTHING
        """), {"id": owner, "subject": "ci-studio-owner", "email": "owner@example.invalid"})
        connection.execute(text("""
            INSERT INTO app_users (id, external_subject, email)
            VALUES (:id, :subject, :email)
            ON CONFLICT (id) DO NOTHING
        """), {"id": other, "subject": "ci-studio-other", "email": "other@example.invalid"})

    project = create_project(owner, {
        "name": "CI private project",
        "source_language_code": "en",
        "target_language_codes": ["hi"],
        "source_authorized": True,
        "authorization_basis": "CI fixture only; not a real media authorization.",
        "processing_consent": True,
    })
    assert project["project_status"] == "draft"
    assert len(list_projects(owner)) == 1
    assert list_projects(other) == []

    # Preparing metadata does not mean bytes were uploaded or validated.
    from app.studio_repository import create_upload_asset
    asset = create_upload_asset(project["id"], owner, {
        "original_filename": "sample.mp4",
        "content_type": "video/mp4",
        "byte_size": 4096,
    })
    assert asset["asset_status"] == "pending"
    job = create_job(project["id"], owner, {
        "target_language_code": "hi",
        "source_asset_id": asset["id"],
    })
    assert job is None


def test_upload_prepare_schema_rejects_unsupported_and_mismatched_files():
    from pydantic import ValidationError
    from app.asset_schemas import UploadPrepare

    valid = UploadPrepare(
        filename="folder\\movie.mp4",
        content_type="video/mp4",
        byte_size=1024,
    )
    assert valid.filename == "movie.mp4"

    with pytest.raises(ValidationError):
        UploadPrepare(filename="movie.exe", content_type="video/mp4", byte_size=1024)

    with pytest.raises(ValidationError):
        UploadPrepare(filename="movie.mp4", content_type="video/webm", byte_size=1024)


def test_upload_prepare_schema_enforces_size_limit():
    from pydantic import ValidationError
    from app.asset_schemas import UploadPrepare, MAX_VIDEO_BYTES

    with pytest.raises(ValidationError):
        UploadPrepare(
            filename="oversized.mp4",
            content_type="video/mp4",
            byte_size=MAX_VIDEO_BYTES + 1,
        )


def test_upload_prepare_route_rejects_anonymous_users():
    response = client.post(
        "/api/v1/studio/projects/40000000-0000-4000-8000-000000000001/assets/prepare",
        json={
            "filename": "movie.mp4",
            "content_type": "video/mp4",
            "byte_size": 1024,
        },
    )
    assert response.status_code == 401


def test_storage_backend_fails_closed_until_provider_is_configured():
    from app.storage import get_storage_backend, StorageNotConfigured

    backend = get_storage_backend()
    with pytest.raises(StorageNotConfigured):
        backend.create_upload_target(
            key="private/test.mp4",
            content_type="video/mp4",
            max_bytes=1024,
            expires_in_seconds=300,
        )
    with pytest.raises(StorageNotConfigured):
        backend.inspect_object(key="private/test.mp4")
    with pytest.raises(StorageNotConfigured):
        backend.delete_object(key="private/test.mp4")
