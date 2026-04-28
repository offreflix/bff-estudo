from fastapi import FastAPI
from .adapters.sqlite_repo import SQLiteUserRepository
from .adapters.http_router import build_router
from .application.use_cases.list_users import ListUsers
from .application.use_cases.get_user import GetUser
from .application.use_cases.create_user import CreateUser
from .application.use_cases.update_user import UpdateUser
from .application.use_cases.get_current_user import GetCurrentUser

repository = SQLiteUserRepository("users.db")

app = FastAPI(title="Users API")
app.include_router(build_router(
    ListUsers(repository),
    GetUser(repository),
    CreateUser(repository),
    UpdateUser(repository),
    GetCurrentUser(repository),
))
