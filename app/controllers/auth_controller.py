from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from ..models.models import User
from ..schemas.schemas import RegisterIn, LoginIn, TokenOut
from ..auth import hash_password, verify_password, create_access_token, create_refresh_token

def register_user(db: Session, payload: RegisterIn):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already in use")
    user = User(name=payload.name, email=payload.email, password_hash=hash_password(payload.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def login_user(db: Session, payload: LoginIn) -> TokenOut:
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    access = create_access_token(sub=user.email)
    refresh = create_refresh_token(sub=user.email)
    return TokenOut(access_token=access, expires_in=60 * 15, refresh_token=refresh)
