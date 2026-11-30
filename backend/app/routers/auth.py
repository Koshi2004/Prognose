from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.deps import get_current_user
from app import models
from app.database import get_db
from app.schemas import UserCreate, UserPublic, Token 
from app.security import (
    hash_password,
    DUMMY_HASH,
    create_access_token,
    verify_password,
)

router = APIRouter(prefix="/auth", tags=["auth"])

def invalid_credentials() -> HTTPException:
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Incorrect email or password",
        headers={"WWW-Authenticate": "Bearer"},
    )

@router.post("/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register(data: UserCreate, db: Session = Depends(get_db)):
    email = data.email.lower().strip()

    existing = db.scalars(select(models.User).where(models.User.email == email)).first()
    if existing:
        raise HTTPException(status_code=409, detail="Email is already registered")

    user = models.User(
        name=data.name.strip(),
        email=email,
        password_hash=hash_password(data.password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Email is already registered")
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(
    form: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    email = form.username.lower().strip()
    user = db.scalars(select(models.User).where(models.User.email == email)).first()

    if user is None:
        verify_password(form.password, DUMMY_HASH)
        raise invalid_credentials()

    if not verify_password(form.password, user.password_hash):
        raise invalid_credentials()

    return Token(access_token=create_access_token(user.id), token_type="bearer")

@router.get("/me", response_model=UserPublic)
def me(current_user: models.User = Depends(get_current_user)):
    return current_user