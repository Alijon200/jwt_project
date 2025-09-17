from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repo import repo_user
from app.repo.repo_user import get_user_by_username
from app.schemas.auth_schemas import SignUpDto, LoginDto, TokenResponse
from app.schemas.schemas_user import UserCreate
from app.schemas.token_schemas import TokenData
from app.security.jwt_utils import create_access_token, create_refresh_token
from app.security.password_utils import hash_password, verify_password


def sign_up(db: Session, signup_dto: SignUpDto):
    db_user = get_user_by_username(db, username=signup_dto.username)

    if db_user:
        raise ValueError("username is already exist")


    user_create = UserCreate(username=signup_dto.username, password=hash_password(signup_dto.password))
    return repo_user.add_user(db, user_create)



def login(db: Session, login_dto: LoginDto):
    db_user = get_user_by_username(db, login_dto.username)

    if not db_user or not verify_password(login_dto.password, db_user.password):
        raise HTTPException(status_code=401, detail="Username or password is not valid")

    role = [role.name for role in db_user.roles]
    access_token = create_access_token(TokenData(username=db_user.username, user_id=db_user.id, roles=role ))
    refresh_token = create_refresh_token(db_user.id)

    return TokenResponse(access_token=access_token, refresh_token=refresh_token)





