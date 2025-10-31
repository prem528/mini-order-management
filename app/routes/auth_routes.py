from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.schemas import RegisterIn, LoginIn, TokenOut, UserOut, RefreshIn
from ..controllers.auth_controller import register_user, login_user
from ..auth import decode_token, create_access_token

# Authentication Routes with prefix `/auth`
router = APIRouter(prefix="/auth", tags=["Auth"])


# Register a new user
@router.post("/register", response_model=UserOut, status_code=201)
def register(payload: RegisterIn, db: Session = Depends(get_db)):
    return register_user(db, payload)


#Login user
# Access token should expire in 15 min .
@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn, db: Session = Depends(get_db)):
    return login_user(db, payload)


#Refresh access token
# User can refresh access token using a valid refresh token.
@router.post("/refresh", response_model=TokenOut)
def refresh(payload: RefreshIn):
    data = decode_token(payload.refresh_token)

    # Check that the provided token is indeed a refresh token
    if data.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )

    # Generate new access token
    new_access = create_access_token(sub=data["sub"])

    return TokenOut(access_token=new_access, expires_in=60 * 15)
