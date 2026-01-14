from  pydantic import BaseModel,EmailStr,constr,StringConstraints
from typing import Optional,Annotated
from datetime import datetime
from enum import Enum
from uuid import UUID

class UserRole(str, Enum):
    admin="admin"
    customer="customer"

class CreateUser(BaseModel):
    name: str
    email: EmailStr
    password: Annotated[str,StringConstraints(min_length=8)]

    class Config:
        min_anystr_length = 3
        extra="forbid"

class ResponseUser(BaseModel):
    id: UUID
    name: str        # no password as this will be returned to the frontend
    email: EmailStr
    role: UserRole

    is_active:bool = True
    is_verified: bool =False

    created_at: datetime
    updated_at:Optional[datetime]

    class Config:
        from_attributes=True

class InternalUser(BaseModel):  # used for password verification , JWT payload createion , middleware authorization , it is for backend use only
    id: UUID
    email: EmailStr
    hashed_password: str
    role: UserRole

    is_active:bool = True
    is_verified: bool =False
