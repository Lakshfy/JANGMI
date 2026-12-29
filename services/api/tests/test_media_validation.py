import json
import subprocess

import pytest

from app.media_validation import (
    MediaValidationError,
    probe_video,
    validate_probe_payload,
)


GOOD = {
    "format": {"duration": "92.5"},
    "streams": [
        {"codec_type": "video", "codec_name": "h264", "width": 1920, "height": 1080},
        {"codec_type": "audio", "codec_name": "aac"},
    ],
}


def test_valid_probe_payload_returns_observed_media_properties():
    result = validate_probe_payload(GOOD, 1024)
    assert result.duration_seconds == 92.5
    assert result.width == 1920
    assert result.height == 1080
    assert result.video_codec == "h264"
    assert result.audio_codecs == ("aac",)


@pytest.mark.parametrize("payload", [
    {"format": {"duration": "nan"}, "streams": GOOD["streams"]},
    {"format": {"duration": "0"}, "streams": GOOD["streams"]},
    {"format": {"duration": "20000"}, "streams": GOOD["streams"]},
    {"format": {"duration": "10"}, "streams": [
        {"codec_type": "audio", "codec_name": "aac"}
    ]},
    {"format": {"duration": "10"}, "streams": [
        {"codec_type": "video", "codec_name": "h264", "width": 640, "height": 480}
    ]},
    {"format": {"duration": "10"}, "streams": [
        {"codec_type": "video", "codec_name": "h264", "width": 9000, "height": 480},
        {"codec_type": "audio", "codec_name": "aac"},
    ]},
])
def test_invalid_media_payloads_are_rejected(payload):
    with pytest.raises(MediaValidationError):
        validate_probe_payload(payload, 1024)


def test_size_limits_are_enforced_even_with_valid_probe():
    with pytest.raises(MediaValidationError):
        validate_probe_payload(GOOD, 0)
    with pytest.raises(MediaValidationError):
        validate_probe_payload(GOOD, 2 * 1024 * 1024 * 1024 + 1)


def test_probe_video_uses_ffprobe_without_shell_and_parses_json(tmp_path, monkeypatch):
    media = tmp_path / "sample.mp4"
    media.write_bytes(b"synthetic-test-file")

    def fake_run(command, **kwargs):
        assert command[0] == "ffprobe"
        assert kwargs["timeout"] == 30
        assert kwargs["check"] is True
        assert "shell" not in kwargs
        return subprocess.CompletedProcess(command, 0, json.dumps(GOOD), "")

    monkeypatch.setattr("app.media_validation.subprocess.run", fake_run)
    result = probe_video(media)
    assert result.byte_size == len(b"synthetic-test-file")
    assert result.video_codec == "h264"


def test_probe_video_rejects_missing_file(tmp_path):
    with pytest.raises(MediaValidationError):
        probe_video(tmp_path / "missing.mp4")


def test_probe_video_handles_timeout(tmp_path, monkeypatch):
    media = tmp_path / "sample.mp4"
    media.write_bytes(b"synthetic-test-file")

    def timeout(*args, **kwargs):
        raise subprocess.TimeoutExpired(args[0], kwargs["timeout"])

    monkeypatch.setattr("app.media_validation.subprocess.run", timeout)
    with pytest.raises(MediaValidationError, match="timed out"):
        probe_video(media)
