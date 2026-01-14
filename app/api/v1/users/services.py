from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from .schemas import ResponseUser
from app.services.user_service import create_user_core

def create_user_api(db:Session,user_data):
    try:
        user=create_user_core(db,user_data)
        return ResponseUser.model_validate(user)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
            )
    