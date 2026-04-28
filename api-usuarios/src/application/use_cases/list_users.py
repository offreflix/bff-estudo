from __future__ import annotations

from ...domain.entities.user import User
from ...domain.repositories.user_repository import UserRepository


class ListUsers:
    def __init__(self, repository: UserRepository):
        self._repository = repository

    def execute(self) -> list[User]:
        return self._repository.list()
