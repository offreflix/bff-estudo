from __future__ import annotations

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository


class UpdateUser:
    def __init__(self, repository: UserRepository):
        self._repository = repository

    def execute(self, user_id: int, name: str | None, avatar: str | None, preferences: list[str] | None) -> User | None:
        return self._repository.update(user_id, name, avatar, preferences)
