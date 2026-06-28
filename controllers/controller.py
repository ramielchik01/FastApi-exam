from datetime import timedelta
from typing import Annotated 
from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from data import get_db
from models.models import UserCreate
from services.service import create_user

from config import ACCESS_TOKEN_EXPIRE_MINUTES
from models.models import Token, User
from fastapi import HTTPException

from services.service import(
    authenticate_user,
    create_access_token,
    get_current_active_user,
)
router = APIRouter()
@router.post('/token')
async def login(
    data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db)
    ) -> Token:
    user = authenticate_user(db, data.username, data.password)
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Incorrect username or password"
        )
    access_token = create_access_token(
        data={"sub":user.username},
        expires_delta= timedelta(minutes= ACCESS_TOKEN_EXPIRE_MINUTES),
    )
    return Token( access_token= access_token, token_type = "bearer")
@router.post('/register')
async def register(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    return create_user(db, user)
@router.get("/users/me")
async def ReadUser(
    CurrentUser: Annotated[User, Depends(get_current_active_user)],
) -> User:
    return CurrentUser
@router.get("/users/me/items")
async def OwnItems(
    CurrentUser: Annotated[User, Depends(get_current_active_user)],
):
    return[{"item.id":"Foo", "owner": CurrentUser.username}]