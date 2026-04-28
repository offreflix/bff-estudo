from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class User:
    id: int
    name: str
    avatar: str | None
    preferences: list[str] = field(default_factory=list)
