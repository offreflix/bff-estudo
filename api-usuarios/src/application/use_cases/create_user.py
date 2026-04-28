from __future__ import annotations

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository


class CreateUser:
    def __init__(self, repository: UserRepository):
        self._repository = repository

    def execute(self, name: str, avatar: str | None, preferences: list[str]) -> User:
        return self._repository.create(name, avatar, preferences)
