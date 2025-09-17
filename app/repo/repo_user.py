from sqlalchemy.orm import Session
from app.models.user import User
from app.services.role_service import create_role
from app.schemas.schemas_user import UserCreate


def add_user( db: Session, user_data: UserCreate,):
    db_user = User(**user_data.model_dump())
    db_user_role = create_role(db,"USER")
    db_user.roles.append(db_user_role)

    db.add(db_user)
    db.commit()

    db.refresh(db_user)

    return db_user


def get_user_by_username(db: Session, username: str):
    db_user = db.query(User).filter_by(username = username).first()

    return db_user


