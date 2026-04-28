from __future__ import annotations

from abc import ABC, abstractmethod
from ..entities.user import User


class UserServicePort(ABC):
    @abstractmethod
    async def get_user(self, user_id: int) -> User | None: ...

    @abstractmethod
    async def list_users(self) -> list[User]: ...
