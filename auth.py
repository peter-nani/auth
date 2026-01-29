from fastapi import APIRouter, Depends, HTTPException, status

from password_manage import get_password_hash
from schema import userBase
from models import User
from db import SessionDep
from security import (
    authenticate_user,
    create_access_token,
    get_current_active_user,
)
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated
from datetime import timedelta
from schema import Token
from fake_db_util import get_users_dict
from config import ACCESS_TOKEN_EXPIRE_MINUTES


auth_router = APIRouter()
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

@auth_router.post("/add_user")
async def add_user(user: userBase, session: SessionDep):
    # Convert Pydantic schema to SQLAlchemy model
    user.hashed_password = get_password_hash(user.hashed_password)
    db_user = User(**user.model_dump())
    
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

@auth_router.post("/token")
async def login_for_access_token(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: SessionDep,
) -> Token:

    fake_users_db = get_users_dict(session)
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return Token(access_token=access_token, token_type="bearer")


@auth_router.get("/users/me/", response_model=User)
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return current_user


@auth_router.get("/users/me/items/")
async def read_own_items(
    current_user: Annotated[User, Depends(get_current_active_user)],
):
    return [{"item_id": "Foo", "owner": current_user.username}]