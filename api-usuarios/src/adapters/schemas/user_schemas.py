from __future__ import annotations

from pydantic import BaseModel
from ...domain.entities.user import User


class UserResponse(BaseModel):
    id: int
    name: str
    avatar: str | None
    preferences: list[str]

    @classmethod
    def from_entity(cls, user: User) -> "UserResponse":
        return cls(
            id=user.id,
            name=user.name,
            avatar=user.avatar,
            preferences=user.preferences,
        )


class UserCreate(BaseModel):
    name: str
    avatar: str | None = None
    preferences: list[str] = []


class UserUpdate(BaseModel):
    name: str | None = None
    avatar: str | None = None
    preferences: list[str] | None = None
