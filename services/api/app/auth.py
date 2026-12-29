"""Authentication boundary for private API routes.

A trusted auth middleware/provider must set request.state.user_id after
validating a session or token. Client-supplied identity headers are ignored.
"""
from uuid import UUID

from fastapi import HTTPException, Request


def require_user_id(request: Request) -> UUID:
    user_id = getattr(request.state, "user_id", None)
    if not user_id:
        raise HTTPException(status_code=401, detail="Authentication required")
    try:
        return UUID(str(user_id))
    except (TypeError, ValueError):
        raise HTTPException(status_code=401, detail="Invalid authenticated identity")
