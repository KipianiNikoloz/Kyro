from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

ActivityLevel = Literal["sedentary", "light", "moderate", "active", "very_active"]
SexValue = Literal["female", "male", "non_binary", "prefer_not_to_say"]


class ProfilePutRequest(BaseModel):
    height_cm: int | None = Field(default=None, ge=80, le=250)
    weight_kg: float | None = Field(default=None, ge=20, le=400)
    age: int | None = Field(default=None, ge=13, le=120)
    sex_optional: SexValue | None = None
    activity_level: ActivityLevel | None = None
    goals_json: dict[str, Any] | None = None
    constraints_json: dict[str, Any] | None = None
    preferences_json: dict[str, Any] | None = None

    model_config = ConfigDict(extra="forbid")


class ProfileResponse(BaseModel):
    user_id: str
    height_cm: int | None
    weight_kg: float | None
    age: int | None
    sex_optional: SexValue | None
    activity_level: ActivityLevel | None
    goals_json: dict[str, Any]
    constraints_json: dict[str, Any]
    preferences_json: dict[str, Any]
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

