"""
用户数据模型
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum

from core.database import Base

class UserRole(str, Enum):
    """用户角色枚举"""
    ADMIN = "admin"
    MODERATOR = "moderator"
    USER = "user"
    GUEST = "guest"

class User(Base):
    """用户模型"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    full_name = Column(String(100))
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default=UserRole.USER)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    posts = relationship("Post", back_populates="author")
    
    def has_role(self, role: UserRole) -> bool:
        """检查用户是否有指定角色"""
        role_hierarchy = {
            UserRole.GUEST: 1,
            UserRole.USER: 2,
            UserRole.MODERATOR: 3,
            UserRole.ADMIN: 4
        }
        
        user_role_level = role_hierarchy.get(UserRole(self.role), 0)
        required_role_level = role_hierarchy.get(role, 0)
        
        return user_role_level >= required_role_level