"""Demo catalogue and rights-aware availability rules.

All records here are fictional interface concepts. They are deliberately
not playable. Replace this in-memory repository with PostgreSQL only after
the persistence and migration plan is approved.
"""
from datetime import date
from typing import Any

CATALOGUE: list[dict[str, Any]] = [
    {
        "id": "concept-001",
        "slug": "beyond-the-monsoon",
        "name": "Beyond the Monsoon",
        "type": "Drama",
        "original_language": "Hindi",
        "description": "A family drama concept set across changing seasons.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["Hindi", "English", "Bengali", "Tamil", "Telugu"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
    {
        "id": "concept-002",
        "slug": "neon-seoul",
        "name": "Neon Seoul",
        "type": "K-drama",
        "original_language": "Korean",
        "description": "A city romance concept under neon skies.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["Korean", "Hindi", "English", "Tamil"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
    {
        "id": "concept-003",
        "slug": "the-last-orbit",
        "name": "The Last Orbit",
        "type": "Sci-fi",
        "original_language": "English",
        "description": "A science-fiction concept at the edge of space.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["English", "Hindi", "Bengali", "Telugu"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
    {
        "id": "concept-004",
        "slug": "paper-kingdom",
        "name": "Paper Kingdom",
        "type": "Animation",
        "original_language": "Japanese",
        "description": "An animated adventure concept drawn from imagination.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["Japanese", "Hindi", "English", "Malayalam"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
    {
        "id": "concept-005",
        "slug": "river-of-stars",
        "name": "River of Stars",
        "type": "Documentary",
        "original_language": "Bengali",
        "description": "A nature documentary concept about life along a river.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["Bengali", "Hindi", "English", "Assamese"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
    {
        "id": "concept-006",
        "slug": "little-big-worlds",
        "name": "Little Big Worlds",
        "type": "Animation",
        "original_language": "Hindi",
        "description": "A family animation concept for all ages.",
        "synopsis": "A fictional title used to demonstrate the future JANGMI catalogue.",
        "audio_languages": ["Hindi", "English", "Tamil", "Kannada"],
        "status": "concept",
        "playback_available": False,
        "rights": None,
    },
]


def is_playback_allowed(
    title: dict[str, Any],
    *,
    territory: str,
    audio_language: str,
    platform: str,
    today: date | None = None,
) -> bool:
    """Fail closed unless a complete, current distribution grant exists."""
    grant = title.get("rights")
    if title.get("status") != "published" or not isinstance(grant, dict):
        return False

    today = today or date.today()
    start = grant.get("start_date")
    end = grant.get("end_date")
    if not start or not end:
        return False

    try:
        if not (date.fromisoformat(start) <= today <= date.fromisoformat(end)):
            return False
    except (TypeError, ValueError):
        return False

    return all(
        [
            grant.get("distribution_allowed") is True,
            territory in grant.get("territories", []),
            audio_language in grant.get("audio_languages", []),
            platform in grant.get("platforms", []),
            (
                audio_language == title.get("original_language")
                or (
                    grant.get("dubbing_allowed") is True
                    and audio_language in grant.get("dub_languages", [])
                )
            ),
        ]
    )


def public_title(title: dict[str, Any]) -> dict[str, Any]:
    """Return safe catalogue fields; never expose private contract metadata."""
    result = {
        key: title[key]
        for key in (
            "id",
            "slug",
            "name",
            "type",
            "original_language",
            "description",
            "synopsis",
            "audio_languages",
            "status",
        )
        if key in title
    }
    # Demo language metadata is a concept only; no media track is ready.
    result["ready_audio_languages"] = []
    return result
