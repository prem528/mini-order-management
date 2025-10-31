from datetime import datetime, timezone
from jose import jwt, JWTError
from passlib.context import CryptContext
from fastapi import HTTPException, status
from .config import SECRET_KEY, access_token_timedelta, refresh_token_timedelta

ALGO = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(raw: str) -> str:
    return pwd_context.hash(raw)

def verify_password(raw: str, hashed: str) -> bool:
    return pwd_context.verify(raw, hashed)

def create_access_token(sub: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": sub, "type": "access", "iat": int(now.timestamp()),
               "exp": int((now + access_token_timedelta()).timestamp())}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGO)

def create_refresh_token(sub: str) -> str:
    now = datetime.now(timezone.utc)
    payload = {"sub": sub, "type": "refresh", "iat": int(now.timestamp()),
               "exp": int((now + refresh_token_timedelta()).timestamp())}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGO)

def decode_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGO])
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
