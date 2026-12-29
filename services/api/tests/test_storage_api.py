from datetime import datetime, timezone
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

import app.main as api_main
from app.auth import require_user_id
from app.storage import StoredObject, UploadTarget

client = TestClient(api_main.app)
OWNER = UUID("40000000-0000-4000-8000-000000000001")
PROJECT = UUID("50000000-0000-4000-8000-000000000001")
ASSET = UUID("60000000-0000-4000-8000-000000000001")


@pytest.fixture(autouse=True)
def studio_auth_and_database(monkeypatch):
    monkeypatch.setattr(api_main, "database_configured", lambda: True)
    api_main.app.dependency_overrides[require_user_id] = lambda: OWNER
    yield
    api_main.app.dependency_overrides.clear()


def test_upload_target_returns_signed_url_for_owned_pending_asset(monkeypatch):
    calls = {}

    class Backend:
        def create_upload_target(self, **kwargs):
            calls.update(kwargs)
            return UploadTarget(
                url="https://storage.invalid/temporary",
                method="PUT",
                headers={"Content-Type": "video/mp4"},
                expires_at=datetime.now(timezone.utc),
            )

    monkeypatch.setattr(api_main.studio_repository, "get_owned_asset", lambda *args: {
        "id": ASSET, "asset_status": "pending",
        "content_type": "video/mp4", "byte_size": 2048,
    })
    monkeypatch.setattr(api_main.studio_repository, "set_asset_uploading", lambda *args: {"asset_status": "uploading"})
    monkeypatch.setattr(api_main, "get_storage_backend", lambda: Backend())
    response = client.post(
        f"/api/v1/studio/projects/{PROJECT}/assets/{ASSET}/upload-target"
    )
    assert response.status_code == 200
    assert response.json()["method"] == "PUT"
    assert calls["max_bytes"] == 2048
    assert calls["expires_in_seconds"] == 300


def test_complete_upload_checks_actual_size_and_promotes_verified_object(monkeypatch):
    calls = {}

    class Backend:
        def inspect_object(self, *, key):
            return StoredObject(
                key=key, byte_size=2048, content_type="video/mp4", etag='"etag"'
            )
        def promote_object(self, *, source_key, destination_key):
            calls["promoted"] = (source_key, destination_key)
        def delete_object(self, *, key):
            calls.setdefault("deleted", []).append(key)

    monkeypatch.setattr(api_main.studio_repository, "get_owned_asset", lambda *args: {
        "id": ASSET, "asset_status": "uploading",
        "content_type": "video/mp4", "byte_size": 2048,
        "storage_key": "studio/temporary/object",
    })
    monkeypatch.setattr(api_main.studio_repository, "mark_asset_validated", lambda *args: {
        "id": ASSET, "asset_status": "validated", "byte_size": 2048,
    })
    monkeypatch.setattr(api_main, "get_storage_backend", lambda: Backend())
    response = client.post(
        f"/api/v1/studio/projects/{PROJECT}/assets/{ASSET}/complete"
    )
    assert response.status_code == 200
    assert response.json()["asset_status"] == "validated"
    assert response.json()["full_media_validation_pending"] is True
    assert calls["promoted"][0] == "studio/temporary/object"
    assert "/verified-" in calls["promoted"][1]


def test_complete_upload_rejects_wrong_size_and_deletes_temporary_object(monkeypatch):
    calls = {}

    class Backend:
        def inspect_object(self, *, key):
            return StoredObject(
                key=key, byte_size=9999, content_type="video/mp4"
            )
        def delete_object(self, *, key):
            calls["deleted"] = key

    monkeypatch.setattr(api_main.studio_repository, "get_owned_asset", lambda *args: {
        "id": ASSET, "asset_status": "uploading",
        "content_type": "video/mp4", "byte_size": 2048,
        "storage_key": "studio/temporary/object",
    })
    monkeypatch.setattr(api_main.studio_repository, "mark_asset_rejected", lambda *args: calls.update(rejected=True))
    monkeypatch.setattr(api_main, "get_storage_backend", lambda: Backend())
    response = client.post(
        f"/api/v1/studio/projects/{PROJECT}/assets/{ASSET}/complete"
    )
    assert response.status_code == 422
    assert calls["deleted"] == "studio/temporary/object"
    assert calls["rejected"] is True
