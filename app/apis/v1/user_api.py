from fastapi import APIRouter, Depends

from app.apis.debs import get_current_user
from app.models.user import User
from app.schemas.schemas_user import UserRespons, RolesRespons


router = APIRouter(prefix="/user", tags=["user"])


@router.get("/me", response_model=UserRespons)
def get_me(current_user: User = Depends(get_current_user)):
    return UserRespons(
        id=current_user.user_id,
        username=current_user.username,
        roles=[RolesRespons(id=role.id, name=role.name) for role in current_user.roles]
    )

