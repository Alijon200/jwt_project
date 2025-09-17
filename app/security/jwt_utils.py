import datetime
from datetime import timedelta

from fastapi import HTTPException
from jose import jwt, ExpiredSignatureError, JWTError
from jose.constants import Algorithms

from app.config import Access_Token_Expire_time, Access_Token_Secret_Key, Refresh_Token_Secret_Key, \
    Refresh_Token_Expire_time
from app.schemas.token_schemas import TokenData


def create_access_token(claim: TokenData):
    claim = claim.model_copy()
    now = datetime.datetime.utcnow()

    expires = now + timedelta(minutes=Access_Token_Expire_time)
    issue_at = now


    to_encode = claim.model_dump()

    to_encode.update({"exp": expires, "iat": issue_at})

    return jwt.encode(to_encode, Access_Token_Secret_Key, Algorithms.HS256)



def create_refresh_token(user_id: int):
    sub = user_id
    now = datetime.datetime.utcnow()

    expires = now + timedelta(days=Refresh_Token_Expire_time)
    issue_at = now

    to_encode = {"exp": expires, "iat": issue_at, "sub": str(sub)}

    return jwt.encode(to_encode, Refresh_Token_Secret_Key, Algorithms.HS256)


def verify_access_token(token: str):
    try:
        payload = jwt.decode(token, Access_Token_Secret_Key, Algorithms.HS256)
        if not payload.get("username") or not payload.get("user_id"):
            raise HTTPException(status_code=401, detail="Token is invalid")
        return TokenData(username=payload.get("username"), user_id=payload.get("user_id"), roles = payload.get("roles"))
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="token is expired")
    except JWTError:
        raise HTTPException(status_code=401, detail="Token is invalid")

