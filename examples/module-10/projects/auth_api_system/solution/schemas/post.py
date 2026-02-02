"""
文章相关的Pydantic模式
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

from .user import UserResponse

class PostCreate(BaseModel):
    """文章创建模式"""
    title: str = Field(..., min_length=1, max_length=200)
    content: str
    is_published: bool = False

class PostUpdate(BaseModel):
    """文章更新模式"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    content: Optional[str] = None
    is_published: Optional[bool] = None

class PostResponse(BaseModel):
    """文章响应模式"""
    id: int
    title: str
    content: str
    author_id: int
    author: UserResponse
    is_published: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True