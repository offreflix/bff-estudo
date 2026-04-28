from __future__ import annotations

from abc import ABC, abstractmethod
from ..entities.user import User


class UserRepository(ABC):
    @abstractmethod
    def list(self) -> list[User]: ...

    @abstractmethod
    def get(self, user_id: int) -> User | None: ...

    @abstractmethod
    def create(self, name: str, avatar: str | None, preferences: list[str]) -> User: ...

    @abstractmethod
    def update(self, user_id: int, name: str | None, avatar: str | None, preferences: list[str] | None) -> User | None: ...
