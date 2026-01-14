from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.api.v1.deps import get_db
from .schemas import CreateUser,ResponseUser
from .services import create_user_api


router=APIRouter()

@router.post("/",response_model=ResponseUser)
def create_user(user:CreateUser,db:Session = Depends(get_db)):
    return create_user_api(db,user)