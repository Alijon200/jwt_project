from typing import List
from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str


class RolesRespons(BaseModel):
    id: int
    name: str


class UserRespons(BaseModel):
    id: int
    username: str
    roles: List[RolesRespons]