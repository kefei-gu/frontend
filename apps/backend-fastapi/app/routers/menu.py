"""Menu endpoints."""

from fastapi import APIRouter, Request

from app.mock_data import DASHBOARD_MENUS
from app.utils import get_current_user, success_response

router = APIRouter()


@router.get("/all")
async def get_all_menus(request: Request):
    get_current_user(request)  # Verify auth
    return success_response(DASHBOARD_MENUS)
