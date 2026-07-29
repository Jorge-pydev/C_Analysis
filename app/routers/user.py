from fastapi import APIRouter, Depends
from app.core.deps import get_current_user
from app.schemas.user import UserRead
from app.models.user import User
import os
# print(" USER ROUTER FILE PATH:", __file__)
# print(" USER ROUTER WORKDIR:", os.getcwd())

# print("USER ROUTER LOADED FROM:", __file__)

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserRead)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user




