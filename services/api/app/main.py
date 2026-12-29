"""JANGMI API — demo and optional PostgreSQL catalogue modes."""
import os
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .catalogue import CATALOGUE, public_title
from .database import check_database, database_configured
from . import repository

app = FastAPI(
    title="JANGMI API",
    version="0.2.0",
    description=(
        "Catalogue metadata API. Demo mode uses fictional concepts; "
        "PostgreSQL mode reads persisted metadata. Playback is not enabled."
    ),
)

origins = [
    origin.strip()
    for origin in os.getenv("JANGMI_CORS_ORIGINS", "http://localhost:3000").split(",")
    if origin.strip()
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["Content-Type", "X-Request-ID"],
)


@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID") or str(uuid4())
    request.state.request_id = request_id
    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id
    return response


@app.get("/health", tags=["system"])
def health():
    if not database_configured():
        return {
            "status": "ok",
            "service": "jangmi-api",
            "version": app.version,
            "catalogue_mode": "demo",
            "database": "not_configured",
        }
    try:
        check_database()
    except Exception:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unavailable",
                "service": "jangmi-api",
                "version": app.version,
                "catalogue_mode": "database",
                "database": "unavailable",
            },
        )
    return {
        "status": "ok",
        "service": "jangmi-api",
        "version": app.version,
        "catalogue_mode": "database",
        "database": "connected",
    }


@app.get("/api/v1/catalogue", tags=["catalogue"])
def list_catalogue(
    search: str | None = Query(default=None, max_length=100),
    genre: str | None = Query(default=None, max_length=50),
    language: str | None = Query(default=None, max_length=50),
):
    """List public metadata only; this endpoint does not grant playback."""
    if database_configured():
        try:
            items = repository.list_titles(search=search, genre=genre, language=language)
        except Exception:
            raise HTTPException(status_code=503, detail="Catalogue database unavailable")
        return {
            "items": items,
            "total": len(items),
            "catalogue_mode": "database",
            "playback_enabled": False,
        }

    items = [public_title(item) for item in CATALOGUE]
    if search:
        term = search.casefold()
        items = [
            item for item in items
            if term in item["name"].casefold()
            or term in item["description"].casefold()
            or term in item["synopsis"].casefold()
        ]
    if genre:
        items = [item for item in items if item["type"].casefold() == genre.casefold()]
    if language:
        items = [
            item for item in items
            if language.casefold() in {value.casefold() for value in item["audio_languages"]}
        ]
    return {
        "items": items,
        "total": len(items),
        "catalogue_mode": "demo",
        "playback_enabled": False,
    }


@app.get("/api/v1/catalogue/{slug}", tags=["catalogue"])
def get_catalogue_title(slug: str):
    """Get public title metadata. It does not authorize or start playback."""
    if database_configured():
        try:
            title = repository.get_title(slug)
        except Exception:
            raise HTTPException(status_code=503, detail="Catalogue database unavailable")
        if title is None:
            raise HTTPException(status_code=404, detail="Catalogue title not found")
        return title

    title = next((item for item in CATALOGUE if item["slug"] == slug), None)
    if title is None:
        raise HTTPException(status_code=404, detail="Catalogue title not found")
    return public_title(title)
