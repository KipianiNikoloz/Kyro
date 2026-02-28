from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.core.db import get_db_session
from app.core.errors import ApiError
from app.models import User, UserProfile
from app.modules.profiles.schemas import ProfilePutRequest, ProfileResponse

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("", response_model=ProfileResponse)
def get_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db_session),
) -> ProfileResponse:
    profile = db.scalar(select(UserProfile).where(UserProfile.user_id == current_user.id))
    if profile is None:
        raise ApiError(404, "PROFILE_NOT_FOUND", "No profile found for current user.")

    return ProfileResponse.model_validate(profile)


@router.put("", response_model=ProfileResponse)
def put_profile(
    payload: ProfilePutRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db_session),
) -> ProfileResponse:
    profile = db.scalar(select(UserProfile).where(UserProfile.user_id == current_user.id))
    if profile is None:
        profile = UserProfile(
            user_id=current_user.id,
            goals_json={},
            constraints_json={},
            preferences_json={},
        )
        db.add(profile)
        db.flush()

    updates = payload.model_dump(exclude_unset=True)
    for field, value in updates.items():
        setattr(profile, field, value)

    db.commit()
    db.refresh(profile)
    return ProfileResponse.model_validate(profile)

