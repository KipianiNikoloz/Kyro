from fastapi import APIRouter, Depends, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth import get_current_session, get_current_user
from app.core.config import get_settings
from app.core.db import get_db_session
from app.core.errors import ApiError
from app.core.security import (
    build_session_expiry,
    generate_session_token,
    hash_password,
    hash_token,
    verify_password,
)
from app.models import AuthSession, User
from app.modules.auth.schemas import (
    AuthMeResponse,
    AuthTokenResponse,
    AuthUserResponse,
    LoginRequest,
    LogoutResponse,
    SignupRequest,
)

router = APIRouter(prefix="/auth", tags=["auth"])


def _create_auth_session(db: Session, user_id: str) -> tuple[str, AuthSession]:
    settings = get_settings()
    raw_token = generate_session_token()
    session = AuthSession(
        user_id=user_id,
        token_hash=hash_token(raw_token),
        expires_at=build_session_expiry(settings.auth_session_hours),
    )
    db.add(session)
    return raw_token, session


@router.post("/signup", response_model=AuthTokenResponse, status_code=status.HTTP_201_CREATED)
def signup(payload: SignupRequest, db: Session = Depends(get_db_session)) -> AuthTokenResponse:
    email = payload.email.strip().lower()
    existing = db.scalar(select(User).where(User.email == email))
    if existing is not None:
        raise ApiError(409, "AUTH_EMAIL_EXISTS", "An account with this email already exists.")

    user = User(email=email, password_hash=hash_password(payload.password))
    db.add(user)
    db.flush()

    access_token, session = _create_auth_session(db, user.id)
    db.commit()
    db.refresh(user)

    return AuthTokenResponse(
        access_token=access_token,
        expires_at=session.expires_at,
        user=AuthUserResponse.model_validate(user),
    )


@router.post("/login", response_model=AuthTokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db_session)) -> AuthTokenResponse:
    email = payload.email.strip().lower()
    user = db.scalar(select(User).where(User.email == email))
    if user is None or not verify_password(payload.password, user.password_hash):
        raise ApiError(401, "AUTH_INVALID_CREDENTIALS", "Invalid email or password.")

    access_token, session = _create_auth_session(db, user.id)
    db.commit()

    return AuthTokenResponse(
        access_token=access_token,
        expires_at=session.expires_at,
        user=AuthUserResponse.model_validate(user),
    )


@router.post("/logout", response_model=LogoutResponse)
def logout(
    session: AuthSession = Depends(get_current_session),
    db: Session = Depends(get_db_session),
) -> LogoutResponse:
    db.delete(session)
    db.commit()
    return LogoutResponse()


@router.get("/me", response_model=AuthMeResponse)
def me(current_user: User = Depends(get_current_user)) -> AuthMeResponse:
    return AuthMeResponse(user=AuthUserResponse.model_validate(current_user))

