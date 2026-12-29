"""Provider-neutral private media storage contracts.

No cloud provider is selected here. The default backend is deliberately
disabled so the API cannot accidentally issue upload URLs or accept media.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Mapping, Protocol


class StorageNotConfigured(RuntimeError):
    """Raised when private media storage has not been configured."""


@dataclass(frozen=True)
class UploadTarget:
    """Short-lived upload destination returned by a concrete storage adapter."""

    url: str
    method: str
    headers: Mapping[str, str]
    expires_at: datetime


@dataclass(frozen=True)
class StoredObject:
    """Server-observed object metadata; never trust client declarations alone."""

    key: str
    byte_size: int
    content_type: str | None
    etag: str | None = None


class StorageBackend(Protocol):
    """Contract implemented by each approved private object-storage provider."""

    def create_upload_target(
        self,
        *,
        key: str,
        content_type: str,
        max_bytes: int,
        expires_in_seconds: int,
    ) -> UploadTarget:
        """Create a private, short-lived upload destination."""
        ...

    def inspect_object(self, *, key: str) -> StoredObject | None:
        """Read object metadata from storage after upload."""
        ...

    def delete_object(self, *, key: str) -> None:
        """Delete an object from private storage."""
        ...


class DisabledStorageBackend:
    """Safe default until a provider is explicitly configured and implemented."""

    def create_upload_target(self, **kwargs) -> UploadTarget:
        raise StorageNotConfigured("Private media storage is not configured")

    def inspect_object(self, *, key: str) -> StoredObject | None:
        raise StorageNotConfigured("Private media storage is not configured")

    def delete_object(self, *, key: str) -> None:
        raise StorageNotConfigured("Private media storage is not configured")


def get_storage_backend() -> StorageBackend:
    """Return the safe default; provider adapters are added only after approval."""
    return DisabledStorageBackend()
