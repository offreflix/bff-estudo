from __future__ import annotations

from fastapi import APIRouter, HTTPException, Header
from ..application.use_cases.list_users import ListUsers
from ..application.use_cases.get_user import GetUser
from ..application.use_cases.create_user import CreateUser
from ..application.use_cases.update_user import UpdateUser
from ..application.use_cases.get_current_user import GetCurrentUser
from .schemas.user_schemas import UserResponse, UserCreate, UserUpdate


def build_router(
    list_users: ListUsers,
    get_user: GetUser,
    create_user: CreateUser,
    update_user: UpdateUser,
    get_current_user: GetCurrentUser,
) -> APIRouter:
    router = APIRouter(prefix="/users")

    @router.get("/me", response_model=UserResponse)
    def me(x_user_id: int = Header(...)):
        user = get_current_user.execute(x_user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserResponse.from_entity(user)

    @router.get("", response_model=list[UserResponse])
    def list_all():
        return [UserResponse.from_entity(u) for u in list_users.execute()]

    @router.get("/{user_id}", response_model=UserResponse)
    def get_one(user_id: int):
        user = get_user.execute(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserResponse.from_entity(user)

    @router.post("", response_model=UserResponse, status_code=201)
    def create(body: UserCreate):
        user = create_user.execute(body.name, body.avatar, body.preferences)
        return UserResponse.from_entity(user)

    @router.put("/{user_id}", response_model=UserResponse)
    def update(user_id: int, body: UserUpdate):
        user = update_user.execute(user_id, body.name, body.avatar, body.preferences)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserResponse.from_entity(user)

    return router
