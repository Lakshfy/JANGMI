"""Private object storage adapters for JANGMI Studio.

Cloudflare R2 uses its S3-compatible API. No credentials or bucket are
provisioned by this code; the adapter is enabled only by explicit environment
configuration. Uploads are short-lived signed PUTs and objects remain private.
"""
import os
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Mapping, Protocol

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError


class StorageNotConfigured(RuntimeError):
    """Raised when private media storage has not been configured."""


class StorageObjectInvalid(ValueError):
    """Raised when uploaded object metadata or its file signature is invalid."""


@dataclass(frozen=True)
class UploadTarget:
    url: str
    method: str
    headers: Mapping[str, str]
    expires_at: datetime


@dataclass(frozen=True)
class StoredObject:
    key: str
    byte_size: int
    content_type: str | None
    etag: str | None = None


class StorageBackend(Protocol):
    def create_upload_target(self, *, key: str, content_type: str,
                             max_bytes: int, expires_in_seconds: int) -> UploadTarget: ...
    def inspect_object(self, *, key: str) -> StoredObject | None: ...
    def delete_object(self, *, key: str) -> None: ...
    def promote_object(self, *, source_key: str, destination_key: str) -> None: ...


class DisabledStorageBackend:
    def create_upload_target(self, **kwargs) -> UploadTarget:
        raise StorageNotConfigured("Private media storage is not configured")
    def inspect_object(self, *, key: str) -> StoredObject | None:
        raise StorageNotConfigured("Private media storage is not configured")
    def delete_object(self, *, key: str) -> None:
        raise StorageNotConfigured("Private media storage is not configured")
    def promote_object(self, *, source_key: str, destination_key: str) -> None:
        raise StorageNotConfigured("Private media storage is not configured")


def _validate_prefix(content_type: str, prefix: bytes) -> None:
    if content_type in {"video/mp4", "video/quicktime"}:
        valid = len(prefix) >= 8 and prefix[4:8] == b"ftyp"
    elif content_type in {"video/webm", "video/x-matroska"}:
        valid = prefix.startswith(bytes.fromhex("1a45dfa3"))
    else:
        valid = False
    if not valid:
        raise StorageObjectInvalid("Uploaded bytes do not match the declared video container")


class R2StorageBackend:
    def __init__(self, *, account_id: str, access_key_id: str,
                 secret_access_key: str, bucket: str):
        self.bucket = bucket
        self.client = boto3.client(
            "s3",
            endpoint_url=f"https://{account_id}.r2.cloudflarestorage.com",
            aws_access_key_id=access_key_id,
            aws_secret_access_key=secret_access_key,
            region_name="auto",
            config=Config(signature_version="s3v4", s3={"addressing_style": "path"}),
        )

    def create_upload_target(self, *, key: str, content_type: str,
                             max_bytes: int, expires_in_seconds: int) -> UploadTarget:
        if not key.startswith("studio/") or ".." in key.split("/"):
            raise ValueError("Storage key is outside the Studio namespace")
        if max_bytes <= 0 or expires_in_seconds < 1 or expires_in_seconds > 900:
            raise ValueError("Invalid upload constraints")
        url = self.client.generate_presigned_url(
            "put_object",
            Params={"Bucket": self.bucket, "Key": key, "ContentType": content_type, "ContentLength": max_bytes},
            ExpiresIn=expires_in_seconds,
            HttpMethod="PUT",
        )
        return UploadTarget(
            url=url,
            method="PUT",
            headers={"Content-Type": content_type},
            expires_at=datetime.now(timezone.utc) + timedelta(seconds=expires_in_seconds),
        )

    def inspect_object(self, *, key: str) -> StoredObject | None:
        if not key.startswith("studio/") or ".." in key.split("/"):
            raise ValueError("Storage key is outside the Studio namespace")
        try:
            head = self.client.head_object(Bucket=self.bucket, Key=key)
            prefix_response = self.client.get_object(
                Bucket=self.bucket, Key=key, Range="bytes=0-63"
            )
            try:
                prefix = prefix_response["Body"].read(64)
            finally:
                prefix_response["Body"].close()
        except ClientError as exc:
            code = str(exc.response.get("Error", {}).get("Code", ""))
            status = exc.response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if code in {"NoSuchKey", "404", "NotFound"} or status == 404:
                return None
            raise
        content_type = head.get("ContentType")
        _validate_prefix(content_type or "", prefix)
        return StoredObject(
            key=key,
            byte_size=int(head.get("ContentLength", 0)),
            content_type=content_type,
            etag=head.get("ETag"),
        )

    def delete_object(self, *, key: str) -> None:
        if not key.startswith("studio/") or ".." in key.split("/"):
            raise ValueError("Storage key is outside the Studio namespace")
        self.client.delete_object(Bucket=self.bucket, Key=key)


    def promote_object(self, *, source_key: str, destination_key: str) -> None:
        for key in (source_key, destination_key):
            if not key.startswith("studio/") or ".." in key.split("/"):
                raise ValueError("Storage key is outside the Studio namespace")
        self.client.copy_object(
            Bucket=self.bucket,
            Key=destination_key,
            CopySource={"Bucket": self.bucket, "Key": source_key},
            MetadataDirective="COPY",
        )
        self.client.delete_object(Bucket=self.bucket, Key=source_key)


def get_storage_backend() -> StorageBackend:
    backend = os.getenv("STORAGE_BACKEND", "disabled").strip().lower()
    if backend != "r2":
        return DisabledStorageBackend()
    required = {
        "account_id": os.getenv("R2_ACCOUNT_ID"),
        "access_key_id": os.getenv("R2_ACCESS_KEY_ID"),
        "secret_access_key": os.getenv("R2_SECRET_ACCESS_KEY"),
        "bucket": os.getenv("R2_BUCKET_NAME"),
    }
    if not all(required.values()):
        raise StorageNotConfigured("R2 is selected but its required credentials are incomplete")
    return R2StorageBackend(**required)
