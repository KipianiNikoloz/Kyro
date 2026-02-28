from datetime import datetime, timezone

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.db import get_db_session
from app.core.errors import ApiError
from app.core.security import hash_token
from app.models import AuthSession, User

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_session(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db_session),
) -> AuthSession:
    if credentials is None or credentials.scheme.lower() != "bearer":
        raise ApiError(401, "AUTH_MISSING_TOKEN", "Authentication token is required.")

    session = db.scalar(
        select(AuthSession).where(AuthSession.token_hash == hash_token(credentials.credentials))
    )
    if session is None:
        raise ApiError(401, "AUTH_INVALID_TOKEN", "Authentication token is invalid.")

    expires_at = session.expires_at
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)

    if expires_at <= datetime.now(timezone.utc):
        db.delete(session)
        db.commit()
        raise ApiError(401, "AUTH_TOKEN_EXPIRED", "Authentication token has expired.")

    return session


def get_current_user(
    session: AuthSession = Depends(get_current_session),
    db: Session = Depends(get_db_session),
) -> User:
    user = db.get(User, session.user_id)
    if user is None:
        raise ApiError(401, "AUTH_INVALID_TOKEN", "Authentication token is invalid.")
    return user
