from __future__ import annotations

import httpx
from ...domain.entities.user import User
from ...domain.ports.user_service import UserServicePort


class HttpxUserClient(UserServicePort):
    def __init__(self, client: httpx.AsyncClient, base_url: str):
        self._client = client
        self._base_url = base_url.rstrip("/")

    def _parse(self, data: dict) -> User:
        return User(
            id=data["id"],
            name=data["name"],
            avatar=data.get("avatar"),
            preferences=data.get("preferences", []),
        )

    async def get_user(self, user_id: int) -> User | None:
        response = await self._client.get(f"{self._base_url}/users/{user_id}")
        if response.status_code == 404:
            return None
        response.raise_for_status()
        return self._parse(response.json())

    async def list_users(self) -> list[User]:
        response = await self._client.get(f"{self._base_url}/users")
        response.raise_for_status()
        return [self._parse(u) for u in response.json()]
