from fastapi import APIRouter, Depends, HTTPException, status
from typing import List, Optional
from app.routes.auth import get_current_user
from app.database import get_user_history

router = APIRouter()

@router.get("/")
async def get_history(current_user: Optional[dict] = Depends(get_current_user)):
    if not current_user:
        return []
    return get_user_history(current_user["id"])

