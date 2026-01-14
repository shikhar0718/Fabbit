from sqlalchemy.orm import Session
from app.models.user import User, UserRole
from app.schemas.user import CreateUser
from app.utils.hash import hash_password

def create_user_core(db:Session, user_data: CreateUser) -> User:
    email=user_data.email.lower().strip()

    existing_user = db.query(User).filter(User.email==email).first()
    if existing_user:
        raise ValueError("User already exists")
    
    hashed_password= hash_password(user_data.password)

    user = User(
        name=user_data.name,
        email=email,
        hash_password=hash_password,
        role=UserRole.customer
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user

