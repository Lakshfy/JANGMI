"""Validated metadata contract for a future private video upload."""
from pathlib import PurePosixPath
import re

from pydantic import BaseModel, Field, field_validator, model_validator

MAX_VIDEO_BYTES = 2 * 1024 * 1024 * 1024
ALLOWED_VIDEO_TYPES = {
    ".mp4": "video/mp4",
    ".webm": "video/webm",
    ".mov": "video/quicktime",
    ".mkv": "video/x-matroska",
}


class UploadPrepare(BaseModel):
    filename: str = Field(min_length=1, max_length=255)
    content_type: str = Field(min_length=1, max_length=120)
    byte_size: int = Field(gt=0, le=MAX_VIDEO_BYTES)

    @field_validator("filename")
    @classmethod
    def normalize_filename(cls, value: str) -> str:
        value = value.replace("\\", "/")
        name = PurePosixPath(value).name.strip()
        if not name or name in {".", ".."}:
            raise ValueError("A valid filename is required")
        if any(ord(char) < 32 or ord(char) == 127 for char in name):
            raise ValueError("Filename contains unsupported control characters")
        if len(name) > 255:
            raise ValueError("Filename is too long")
        return name

    @field_validator("content_type")
    @classmethod
    def normalize_content_type(cls, value: str) -> str:
        return value.strip().lower()

    @model_validator(mode="after")
    def check_extension_and_media_type(self):
        suffix = PurePosixPath(self.filename).suffix.lower()
        expected = ALLOWED_VIDEO_TYPES.get(suffix)
        if expected is None or self.content_type != expected:
            raise ValueError("Supported video types are MP4, WebM, MOV and MKV")
        return self


class UploadAssetPublic(BaseModel):
    id: str
    project_id: str
    original_filename: str
    content_type: str
    byte_size: int
    asset_status: str
    upload_enabled: bool
    message: str
