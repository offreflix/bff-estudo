from __future__ import annotations

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository


class GetCurrentUser:
    def __init__(self, repository: UserRepository):
        self._repository = repository

    def execute(self, user_id: int) -> User | None:
        return self._repository.get(user_id)
