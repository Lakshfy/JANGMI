"""Request/response contracts for Studio."""
from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, ConfigDict


class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=160)
    source_language_code: str = Field(min_length=2, max_length=12)
    target_language_codes: list[str] = Field(min_length=1, max_length=20)
    source_authorized: bool
    authorization_basis: str = Field(min_length=10, max_length=500)
    processing_consent: bool


class ProjectPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str
    source_language_code: str | None
    target_language_codes: list[str]
    project_status: str
    created_at: datetime
    updated_at: datetime


class JobCreate(BaseModel):
    target_language_code: str = Field(min_length=2, max_length=12)
    source_asset_id: UUID


class JobPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    project_id: UUID
    target_language_code: str
    job_status: str
    progress_percent: int
    attempt_count: int
    created_at: datetime
    updated_at: datetime
