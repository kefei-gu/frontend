"""Authentication endpoints."""

from fastapi import APIRouter, Request, Response
from pydantic import BaseModel

from app.mock_data import MOCK_CODES, MOCK_USERS
from app.utils import (
    create_access_token,
    create_refresh_token,
    error_response,
    get_current_user,
    success_response,
    verify_token,
)

router = APIRouter()


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
async def login(body: LoginRequest, response: Response):
    user = next(
        (u for u in MOCK_USERS if u["username"] == body.username and u["password"] == body.password),
        None,
    )
    if not user:
        return error_response("Invalid username or password", "401")

    access_token = create_access_token(user)
    refresh_token = create_refresh_token(user)

    response.set_cookie(
        key="jwt",
        value=refresh_token,
        httponly=True,
        samesite="none",
        secure=True,
        max_age=86400 * 30,
    )

    user_data = {k: v for k, v in user.items() if k != "password"}
    return success_response({**user_data, "accessToken": access_token})


@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie("jwt")
    return success_response("")


@router.post("/refresh")
async def refresh(request: Request, response: Response):
    refresh_token = request.cookies.get("jwt")
    if not refresh_token:
        return error_response("No refresh token", "403")

    try:
        payload = verify_token(refresh_token)
    except Exception:
        return error_response("Invalid refresh token", "403")

    user = next((u for u in MOCK_USERS if u["username"] == payload.get("username")), None)
    if not user:
        return error_response("User not found", "403")

    new_access_token = create_access_token(user)
    new_refresh_token = create_refresh_token(user)
    response.set_cookie(
        key="jwt",
        value=new_refresh_token,
        httponly=True,
        samesite="none",
        secure=True,
        max_age=86400 * 30,
    )
    return success_response(new_access_token)


@router.get("/codes")
async def get_codes(request: Request):
    user = get_current_user(request)
    codes = MOCK_CODES.get(user.get("username", ""), [])
    return success_response(codes)
