from sqlalchemy import Column,Integer,String,Boolean,Float,DateTime
from datetime import datetime,UTCw,timezone

from app.core.database import Base

class Product(Base):
    __tablename__="products"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String,nullable=False)
    description = Column(String,nullable=True)
    slug=Column(String,nullable=False,unique=True,index=True)
    price=Column(Integer, nullable=False)
    discount_price=Column(Integer,nullable=True)
    stock_quantity=Column(Integer,nullable=False)

    is_active = Column(Boolean,default=True)
    is_featured=Column(Boolean,nullable=False,default=False)
    is_customizable=Column(Boolean,default=False)

    created_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc)
    )

    updated_at = Column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    onupdate=lambda: datetime.now(timezone.utc)
    )
