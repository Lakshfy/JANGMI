"""Full media probing for quarantined Studio uploads.

This module is called by a trusted worker after an object is downloaded to a
private temporary path. It never trusts browser-supplied media metadata.
"""
import json
import math
import os
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any

MAX_VIDEO_BYTES = 2 * 1024 * 1024 * 1024
MAX_DURATION_SECONDS = 4 * 60 * 60
MAX_WIDTH = 7680
MAX_HEIGHT = 4320
FFPROBE_TIMEOUT_SECONDS = 30


class MediaValidationError(ValueError):
    """The media file is missing, malformed, unsafe, or outside product limits."""


@dataclass(frozen=True)
class MediaProbe:
    byte_size: int
    duration_seconds: float
    video_codec: str
    width: int
    height: int
    audio_codecs: tuple[str, ...]


def _positive_int(value: Any, field: str) -> int:
    try:
        result = int(value)
    except (TypeError, ValueError):
        raise MediaValidationError(f"Invalid {field} reported by media probe")
    if result <= 0:
        raise MediaValidationError(f"Invalid {field} reported by media probe")
    return result


def validate_probe_payload(payload: dict[str, Any], byte_size: int) -> MediaProbe:
    if byte_size <= 0 or byte_size > MAX_VIDEO_BYTES:
        raise MediaValidationError("File size is outside supported limits")
    fmt = payload.get("format") or {}
    try:
        duration = float(fmt.get("duration"))
    except (TypeError, ValueError):
        raise MediaValidationError("Video duration could not be determined")
    if not math.isfinite(duration) or duration <= 0 or duration > MAX_DURATION_SECONDS:
        raise MediaValidationError("Video duration is outside supported limits")

    streams = payload.get("streams")
    if not isinstance(streams, list):
        raise MediaValidationError("Media streams could not be inspected")
    video_streams = [s for s in streams if s.get("codec_type") == "video"]
    audio_streams = [s for s in streams if s.get("codec_type") == "audio"]
    if not video_streams:
        raise MediaValidationError("A video stream is required")
    if not audio_streams:
        raise MediaValidationError("An audio stream is required for dubbing")

    video = video_streams[0]
    width = _positive_int(video.get("width"), "video width")
    height = _positive_int(video.get("height"), "video height")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise MediaValidationError("Video resolution exceeds supported limits")
    video_codec = str(video.get("codec_name") or "").strip()
    audio_codecs = tuple(
        str(stream.get("codec_name") or "").strip()
        for stream in audio_streams
    )
    if not video_codec or any(not codec for codec in audio_codecs):
        raise MediaValidationError("Media codec information is incomplete")

    return MediaProbe(
        byte_size=byte_size,
        duration_seconds=duration,
        video_codec=video_codec,
        width=width,
        height=height,
        audio_codecs=audio_codecs,
    )


def probe_video(path: str | os.PathLike[str]) -> MediaProbe:
    """Inspect an already-quarantined local file using ffprobe without a shell."""
    media_path = Path(path)
    try:
        if not media_path.is_file():
            raise MediaValidationError("Quarantined media file was not found")
        byte_size = media_path.stat().st_size
    except OSError:
        raise MediaValidationError("Quarantined media file could not be accessed")

    if byte_size <= 0 or byte_size > MAX_VIDEO_BYTES:
        raise MediaValidationError("File size is outside supported limits")

    command = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration:stream=codec_type,codec_name,width,height",
        "-of", "json", str(media_path),
    ]
    try:
        completed = subprocess.run(
            command,
            check=True,
            capture_output=True,
            text=True,
            timeout=FFPROBE_TIMEOUT_SECONDS,
        )
        payload = json.loads(completed.stdout)
    except FileNotFoundError:
        raise MediaValidationError("Media validation service is unavailable")
    except subprocess.TimeoutExpired:
        raise MediaValidationError("Media probing timed out")
    except (subprocess.CalledProcessError, json.JSONDecodeError):
        raise MediaValidationError("File is not a readable supported video")

    if not isinstance(payload, dict):
        raise MediaValidationError("Media probe returned an invalid response")
    return validate_probe_payload(payload, byte_size)
