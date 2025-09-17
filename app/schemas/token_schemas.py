from pydantic import BaseModel
from typing import List

class TokenData(BaseModel):
    user_id: int
    username: str
    roles: List[str]





