from __future__ import annotations

from ...domain.entities.user import User
from ...domain.ports.user_service import UserServicePort


class GetProfile:
    def __init__(self, user_service: UserServicePort):
        self._users = user_service

    async def execute(self, user_id: int) -> User | None:
        return await self._users.get_user(user_id)
