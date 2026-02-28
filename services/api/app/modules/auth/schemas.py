from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class SignupRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

    model_config = ConfigDict(extra="forbid")


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

    model_config = ConfigDict(extra="forbid")


class AuthUserResponse(BaseModel):
    id: str
    email: EmailStr
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AuthTokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
    expires_at: datetime
    user: AuthUserResponse

    model_config = ConfigDict(extra="forbid")


class AuthMeResponse(BaseModel):
    user: AuthUserResponse

    model_config = ConfigDict(extra="forbid")


class LogoutResponse(BaseModel):
    status: Literal["logged_out"] = "logged_out"

    model_config = ConfigDict(extra="forbid")

