from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal, List
from datetime import datetime
from ..models.models import OrderStatus 

# Auth
class RegisterIn(BaseModel):
    name: str = Field(..., min_length=2)
    email: EmailStr
    password: str = Field(..., min_length=6)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    refresh_token: Optional[str] = None

class RefreshIn(BaseModel):
    refresh_token: str

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime
    class Config:
        from_attributes = True

# Orders
class OrderCreateIn(BaseModel):
    product_name: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)

class OrderOut(BaseModel):
    id: int
    product_name: str
    amount: float
    status: OrderStatus  
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        use_enum_values = True  


