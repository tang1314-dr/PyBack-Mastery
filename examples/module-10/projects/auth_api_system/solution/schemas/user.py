"""
用户相关的Pydantic模式
"""

from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

from models.user import UserRole

class UserCreate(BaseModel):
    """用户创建模式"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = Field(None, max_length=100)
    password: str = Field(..., min_length=8)

class UserLogin(BaseModel):
    """用户登录模式"""
    username: str
    password: str

class UserResponse(BaseModel):
    """用户响应模式"""
    id: int
    username: str
    email: str
    full_name: Optional[str]
    role: UserRole
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    """用户更新模式"""
    full_name: Optional[str] = Field(None, max_length=100)
    email: Optional[EmailStr] = None

class Token(BaseModel):
    """令牌模式"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int

class TokenData(BaseModel):
    """令牌数据模式"""
    username: Optional[str] = None
    user_id: Optional[int] = None
    role: Optional[str] = None