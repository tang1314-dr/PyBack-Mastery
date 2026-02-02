"""
博客数据库设计 - 练习项目脚手架

任务要求：
1. 设计用户表（User）
2. 设计文章表（Post）
3. 设计评论表（Comment）
4. 建立表之间的关系（一对多、多对多）
5. 实现基本的CRUD操作
6. 编写查询函数（按作者查询文章、获取文章评论等）

安装依赖：
pip install sqlalchemy

运行方式：
python models.py
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func
from datetime import datetime
from typing import List, Optional

# 创建基础模型类
Base = declarative_base()

# TODO: 定义文章标签的多对多关联表
# 提示：使用Table创建关联表，包含post_id和tag_id外键
post_tag_association = None

class User(Base):
    """用户模型"""
    __tablename__ = 'users'
    
    # TODO: 定义用户表字段
    # 提示：需要id、username、email、password_hash、is_active、created_at等字段
    pass
    
    # TODO: 定义关系
    # 提示：用户与文章是一对多关系，用户与评论是一对多关系
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"

class Category(Base):
    """文章分类模型"""
    __tablename__ = 'categories'
    
    # TODO: 定义分类表字段
    # 提示：需要id、name、description、created_at等字段
    pass
    
    # TODO: 定义关系
    # 提示：分类与文章是一对多关系
    
    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"

class Tag(Base):
    """文章标签模型"""
    __tablename__ = 'tags'
    
    # TODO: 定义标签表字段
    # 提示：需要id、name、created_at等字段
    pass
    
    # TODO: 定义关系
    # 提示：标签与文章是多对多关系
    
    def __repr__(self):
        return f"<Tag(id={self.id}, name='{self.name}')>"

class Post(Base):
    """文章模型"""
    __tablename__ = 'posts'
    
    # TODO: 定义文章表字段
    # 提示：需要id、title、content、summary、author_id、category_id、
    #      is_published、view_count、created_at、updated_at等字段
    pass
    
    # TODO: 定义关系
    # 提示：文章与用户是多对一关系，文章与分类是多对一关系，
    #      文章与评论是一对多关系，文章与标签是多对多关系
    
    def __repr__(self):
        return f"<Post(id={self.id}, title='{self.title}')>"

class Comment(Base):
    """评论模型"""
    __tablename__ = 'comments'
    
    # TODO: 定义评论表字段
    # 提示：需要id、content、author_id、post_id、parent_id（用于回复）、
    #      is_approved、created_at等字段
    pass
    
    # TODO: 定义关系
    # 提示：评论与用户是多对一关系，评论与文章是多对一关系，
    #      评论可以有父评论（自关联）
    
    def __repr__(self):
        return f"<Comment(id={self.id}, post_id={self.post_id})>"

class BlogDatabase:
    """博客数据库管理类"""
    
    def __init__(self, database_url: str = "sqlite:///blog.db"):
        """初始化数据库连接"""
        # TODO: 创建数据库引擎和会话
        pass
    
    def create_tables(self):
        """创建所有表"""
        # TODO: 创建数据库表
        pass
    
    def get_session(self):
        """获取数据库会话"""
        # TODO: 返回数据库会话
        pass
    
    # ===== 用户相关操作 =====
    
    def create_user(self, username: str, email: str, password_hash: str) -> Optional[User]:
        """创建用户"""
        # TODO: 实现创建用户功能
        pass
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """根据ID获取用户"""
        # TODO: 实现根据ID获取用户
        pass
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """根据用户名获取用户"""
        # TODO: 实现根据用户名获取用户
        pass
    
    # ===== 分类相关操作 =====
    
    def create_category(self, name: str, description: str = None) -> Optional[Category]:
        """创建分类"""
        # TODO: 实现创建分类功能
        pass
    
    def get_all_categories(self) -> List[Category]:
        """获取所有分类"""
        # TODO: 实现获取所有分类
        pass
    
    # ===== 标签相关操作 =====
    
    def create_tag(self, name: str) -> Optional[Tag]:
        """创建标签"""
        # TODO: 实现创建标签功能
        pass
    
    def get_or_create_tag(self, name: str) -> Tag:
        """获取或创建标签"""
        # TODO: 实现获取或创建标签（如果不存在则创建）
        pass
    
    # ===== 文章相关操作 =====
    
    def create_post(self, title: str, content: str, author_id: int, 
                   category_id: int = None, summary: str = None, 
                   tag_names: List[str] = None) -> Optional[Post]:
        """创建文章"""
        # TODO: 实现创建文章功能，包括处理标签关联
        pass
    
    def get_post_by_id(self, post_id: int) -> Optional[Post]:
        """根据ID获取文章"""
        # TODO: 实现根据ID获取文章
        pass
    
    def get_posts_by_author(self, author_id: int) -> List[Post]:
        """获取作者的所有文章"""
        # TODO: 实现获取作者的所有文章
        pass
    
    def get_posts_by_category(self, category_id: int) -> List[Post]:
        """获取分类下的所有文章"""
        # TODO: 实现获取分类下的所有文章
        pass
    
    def get_published_posts(self, limit: int = 10) -> List[Post]:
        """获取已发布的文章"""
        # TODO: 实现获取已发布的文章，按创建时间倒序
        pass
    
    def search_posts(self, keyword: str) -> List[Post]:
        """搜索文章"""
        # TODO: 实现文章搜索功能（标题和内容）
        pass
    
    def update_post_view_count(self, post_id: int):
        """更新文章浏览量"""
        # TODO: 实现更新文章浏览量
        pass
    
    # ===== 评论相关操作 =====
    
    def create_comment(self, content: str, author_id: int, post_id: int, 
                      parent_id: int = None) -> Optional[Comment]:
        """创建评论"""
        # TODO: 实现创建评论功能
        pass
    
    def get_post_comments(self, post_id: int) -> List[Comment]:
        """获取文章的所有评论"""
        # TODO: 实现获取文章评论，按创建时间排序
        pass
    
    def get_comment_replies(self, comment_id: int) -> List[Comment]:
        """获取评论的回复"""
        # TODO: 实现获取评论的回复
        pass
    
    # ===== 统计相关操作 =====
    
    def get_blog_statistics(self) -> dict:
        """获取博客统计信息"""
        # TODO: 实现获取博客统计信息
        # 包括：用户数、文章数、评论数、分类数、标签数等
        pass
    
    def get_popular_posts(self, limit: int = 5) -> List[Post]:
        """获取热门文章（按浏览量）"""
        # TODO: 实现获取热门文章
        pass
    
    def get_recent_comments(self, limit: int = 10) -> List[Comment]:
        """获取最新评论"""
        # TODO: 实现获取最新评论
        pass

def test_blog_database():
    """测试博客数据库功能"""
    print("=== 博客数据库测试 ===")
    
    # TODO: 创建数据库实例并测试各种功能
    # 1. 创建用户
    # 2. 创建分类和标签
    # 3. 创建文章
    # 4. 创建评论
    # 5. 测试各种查询功能
    # 6. 测试统计功能
    
    pass

if __name__ == "__main__":
    test_blog_database()