import io
import pytest

from app import storage


def test_r2_signed_upload_binds_exact_size(monkeypatch):
    captured = {}

    class FakeS3:
        def generate_presigned_url(self, operation, Params, ExpiresIn, HttpMethod):
            captured.update(operation=operation, params=Params, expires=ExpiresIn, method=HttpMethod)
            return "https://storage.invalid/signed"

    monkeypatch.setattr(storage.boto3, "client", lambda *args, **kwargs: FakeS3())
    backend = storage.R2StorageBackend(
        account_id="account", access_key_id="key",
        secret_access_key="secret", bucket="private-media",
    )
    target = backend.create_upload_target(
        key="studio/user/project/asset/object",
        content_type="video/mp4", max_bytes=123456, expires_in_seconds=300,
    )
    assert target.url.endswith("/signed")
    assert target.method == "PUT"
    assert captured["params"]["ContentLength"] == 123456
    assert captured["expires"] == 300


def test_r2_inspection_checks_size_type_and_container_signature(monkeypatch):
    class FakeS3:
        def head_object(self, **kwargs):
            return {"ContentLength": 2048, "ContentType": "video/mp4", "ETag": '"abc"'}
        def get_object(self, **kwargs):
            return {"Body": io.BytesIO(bytes.fromhex("000000186674797069736f6d") + b"0" * 48)}

    monkeypatch.setattr(storage.boto3, "client", lambda *args, **kwargs: FakeS3())
    backend = storage.R2StorageBackend(
        account_id="account", access_key_id="key",
        secret_access_key="secret", bucket="private-media",
    )
    result = backend.inspect_object(key="studio/user/project/asset/object")
    assert result.byte_size == 2048
    assert result.content_type == "video/mp4"


def test_r2_inspection_rejects_wrong_file_signature(monkeypatch):
    class FakeS3:
        def head_object(self, **kwargs):
            return {"ContentLength": 2048, "ContentType": "video/mp4"}
        def get_object(self, **kwargs):
            return {"Body": io.BytesIO(b"not a video container" + b"0" * 40)}

    monkeypatch.setattr(storage.boto3, "client", lambda *args, **kwargs: FakeS3())
    backend = storage.R2StorageBackend(
        account_id="account", access_key_id="key",
        secret_access_key="secret", bucket="private-media",
    )
    with pytest.raises(storage.StorageObjectInvalid):
        backend.inspect_object(key="studio/user/project/asset/object")
