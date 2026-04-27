"""User endpoints."""

from fastapi import APIRouter, Request

from app.mock_data import MOCK_USERS
from app.utils import get_current_user, success_response

router = APIRouter()


@router.get("/info")
async def get_user_info(request: Request):
    token_data = get_current_user(request)
    user = next((u for u in MOCK_USERS if u["username"] == token_data.get("username")), None)
    if not user:
        return {"code": -1, "data": None, "error": "User not found", "message": "error"}
    user_info = {k: v for k, v in user.items() if k != "password"}
    return success_response(user_info)
