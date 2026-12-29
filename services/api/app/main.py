"""JANGMI API — initial FastAPI foundation."""
import os
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware

from .catalogue import CATALOGUE, public_title

app = FastAPI(
    title="JANGMI API",
    version="0.1.0",
    description=(
        "Initial API foundation. Catalogue records are fictional concepts; "
        "streaming, accounts and dubbing are not enabled."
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
    return {"status": "ok", "service": "jangmi-api", "version": app.version}


@app.get("/api/v1/catalogue", tags=["catalogue"])
def list_catalogue(
    search: str | None = Query(default=None, max_length=100),
    genre: str | None = Query(default=None, max_length=50),
    language: str | None = Query(default=None, max_length=50),
):
    """List public catalogue metadata; optional filters are case-insensitive."""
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
    return {"items": items, "total": len(items), "catalogue_mode": "demo"}


@app.get("/api/v1/catalogue/{slug}", tags=["catalogue"])
def get_catalogue_title(slug: str):
    """Get one public title record. This endpoint does not authorize playback."""
    title = next((item for item in CATALOGUE if item["slug"] == slug), None)
    if title is None:
        raise HTTPException(status_code=404, detail="Catalogue title not found")
    return public_title(title)
