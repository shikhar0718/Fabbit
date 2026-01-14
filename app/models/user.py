import uuid
from sqlalchemy import Column,Integer,String,Boolean,DateTime, Enum as SQLEnum
from datetime import datetime,timezone
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from enum import Enum

from app.core.database import Base

class UserRole(str,Enum):
    admin="admin"
    customer="customer"

class User(Base):
    __tablename__ = "users"

    id=Column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
        )

    name=Column(String(100),nullable=False)
    email=Column(
        String(255),
        nullable=False,
        unique=True,
        index=True
    )

    hashed_password=Column(String,nullable=False)

    role=Column(
        SQLEnum(UserRole,name="user_roles"),
        nullable=False,
        default=UserRole.customer
    )

    is_active=Column(
        Boolean,
        default=True,
        nullable=False)
    
    is_verified=Column(
        Boolean,
        default=False,
        nullable=False)
    
    created_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc)
    )

    updated_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    onupdate=lambda: datetime.now(timezone.utc)
    )
