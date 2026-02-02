"""
博客数据库设计 - 完整解决方案

这是练习项目的参考实现，展示了如何使用SQLAlchemy设计完整的博客数据库。
"""

from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Table, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
from typing import List, Optional
import os

# 创建基础模型类
Base = declarative_base()

# 文章标签的多对多关联表
post_tag_association = Table(
    'post_tags',
    Base.metadata,
    Column('post_id', Integer, ForeignKey('posts.id'), primary_key=True),
    Column('tag_id', Integer, ForeignKey('tags.id'), primary_key=True)
)

class User(Base):
    """用户模型"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, comment="用户名")
    email = Column(String(255), unique=True, nullable=False, comment="邮箱")
    password_hash = Column(String(255), comment="密码哈希")
    is_active = Column(Boolean, default=True, comment="是否激活")
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    
    # 关系定义
    posts = relationship("Post", back_populates="author")
    comments = relationship("Comment", back_populates="author")
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}')>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Category(Base):
    """文章分类模型"""
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False, comment="分类名称")
    description = Column(Text, comment="分类描述")
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    
    # 关系定义
    posts = relationship("Post", back_populates="category")
    
    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"

class Tag(Base):
    """文章标签模型"""
    __tablename__ = 'tags'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False, comment="标签名称")
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    
    # 关系定义
    posts = relationship("Post", secondary=post_tag_association, back_populates="tags")
    
    def __repr__(self):
        return f"<Tag(id={self.id}, name='{self.name}')>"

class Post(Base):
    """文章模型"""
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False, comment="文章标题")
    content = Column(Text, nullable=False, comment="文章内容")
    summary = Column(Text, comment="文章摘要")
    author_id = Column(Integer, ForeignKey('users.id'), nullable=False, comment="作者ID")
    category_id = Column(Integer, ForeignKey('categories.id'), comment="分类ID")
    is_published = Column(Boolean, default=False, comment="是否发布")
    view_count = Column(Integer, default=0, comment="浏览量")
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), comment="更新时间")
    
    # 关系定义
    author = relationship("User", back_populates="posts")
    category = relationship("Category", back_populates="posts")
    comments = relationship("Comment", back_populates="post")
    tags = relationship("Tag", secondary=post_tag_association, back_populates="posts")
    
    def __repr__(self):
        return f"<Post(id={self.id}, title='{self.title}')>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'content': self.content,
            'summary': self.summary,
            'author_id': self.author_id,
            'category_id': self.category_id,
            'is_published': self.is_published,
            'view_count': self.view_count,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Comment(Base):
    """评论模型"""
    __tablename__ = 'comments'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    content = Column(Text, nullable=False, comment="评论内容")
    author_id = Column(Integer, ForeignKey('users.id'), nullable=False, comment="评论者ID")
    post_id = Column(Integer, ForeignKey('posts.id'), nullable=False, comment="文章ID")
    parent_id = Column(Integer, ForeignKey('comments.id'), comment="父评论ID")
    is_approved = Column(Boolean, default=True, comment="是否审核通过")
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    
    # 关系定义
    author = relationship("User", back_populates="comments")
    post = relationship("Post", back_populates="comments")
    parent = relationship("Comment", remote_side=[id])
    replies = relationship("Comment")
    
    def __repr__(self):
        return f"<Comment(id={self.id}, post_id={self.post_id})>"

class BlogDatabase:
    """博客数据库管理类"""
    
    def __init__(self, database_url: str = "sqlite:///blog.db"):
        """初始化数据库连接"""
        self.engine = create_engine(database_url, echo=False)
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
    
    def create_tables(self):
        """创建所有表"""
        Base.metadata.create_all(bind=self.engine)
        print("数据库表创建完成")
    
    def get_session(self):
        """获取数据库会话"""
        return self.SessionLocal()
    
    # ===== 用户相关操作 =====
    
    def create_user(self, username: str, email: str, password_hash: str) -> Optional[User]:
        """创建用户"""
        session = self.get_session()
        try:
            user = User(username=username, email=email, password_hash=password_hash)
            session.add(user)
            session.commit()
            session.refresh(user)
            print(f"创建用户成功: {user}")
            return user
        except Exception as e:
            session.rollback()
            print(f"创建用户失败: {e}")
            return None
        finally:
            session.close()
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """根据ID获取用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.id == user_id).first()
            return user
        finally:
            session.close()
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """根据用户名获取用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.username == username).first()
            return user
        finally:
            session.close()
    
    # ===== 分类相关操作 =====
    
    def create_category(self, name: str, description: str = None) -> Optional[Category]:
        """创建分类"""
        session = self.get_session()
        try:
            category = Category(name=name, description=description)
            session.add(category)
            session.commit()
            session.refresh(category)
            print(f"创建分类成功: {category}")
            return category
        except Exception as e:
            session.rollback()
            print(f"创建分类失败: {e}")
            return None
        finally:
            session.close()
    
    def get_all_categories(self) -> List[Category]:
        """获取所有分类"""
        session = self.get_session()
        try:
            categories = session.query(Category).order_by(Category.name).all()
            return categories
        finally:
            session.close()
    
    # ===== 标签相关操作 =====
    
    def create_tag(self, name: str) -> Optional[Tag]:
        """创建标签"""
        session = self.get_session()
        try:
            tag = Tag(name=name)
            session.add(tag)
            session.commit()
            session.refresh(tag)
            print(f"创建标签成功: {tag}")
            return tag
        except Exception as e:
            session.rollback()
            print(f"创建标签失败: {e}")
            return None
        finally:
            session.close()
    
    def get_or_create_tag(self, name: str) -> Tag:
        """获取或创建标签"""
        session = self.get_session()
        try:
            tag = session.query(Tag).filter(Tag.name == name).first()
            if not tag:
                tag = Tag(name=name)
                session.add(tag)
                session.commit()
                session.refresh(tag)
                print(f"创建新标签: {tag}")
            return tag
        finally:
            session.close()
    
    # ===== 文章相关操作 =====
    
    def create_post(self, title: str, content: str, author_id: int, 
                   category_id: int = None, summary: str = None, 
                   tag_names: List[str] = None) -> Optional[Post]:
        """创建文章"""
        session = self.get_session()
        try:
            post = Post(
                title=title,
                content=content,
                author_id=author_id,
                category_id=category_id,
                summary=summary
            )
            
            # 处理标签
            if tag_names:
                for tag_name in tag_names:
                    tag = session.query(Tag).filter(Tag.name == tag_name).first()
                    if not tag:
                        tag = Tag(name=tag_name)
                        session.add(tag)
                    post.tags.append(tag)
            
            session.add(post)
            session.commit()
            session.refresh(post)
            print(f"创建文章成功: {post}")
            return post
        except Exception as e:
            session.rollback()
            print(f"创建文章失败: {e}")
            return None
        finally:
            session.close()
    
    def get_post_by_id(self, post_id: int) -> Optional[Post]:
        """根据ID获取文章"""
        session = self.get_session()
        try:
            post = session.query(Post).filter(Post.id == post_id).first()
            return post
        finally:
            session.close()
    
    def get_posts_by_author(self, author_id: int) -> List[Post]:
        """获取作者的所有文章"""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(
                Post.author_id == author_id
            ).order_by(Post.created_at.desc()).all()
            return posts
        finally:
            session.close()
    
    def get_posts_by_category(self, category_id: int) -> List[Post]:
        """获取分类下的所有文章"""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(
                Post.category_id == category_id,
                Post.is_published == True
            ).order_by(Post.created_at.desc()).all()
            return posts
        finally:
            session.close()
    
    def get_published_posts(self, limit: int = 10) -> List[Post]:
        """获取已发布的文章"""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(
                Post.is_published == True
            ).order_by(Post.created_at.desc()).limit(limit).all()
            return posts
        finally:
            session.close()
    
    def search_posts(self, keyword: str) -> List[Post]:
        """搜索文章"""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(
                Post.is_published == True,
                (Post.title.contains(keyword) | Post.content.contains(keyword))
            ).order_by(Post.created_at.desc()).all()
            return posts
        finally:
            session.close()
    
    def update_post_view_count(self, post_id: int):
        """更新文章浏览量"""
        session = self.get_session()
        try:
            post = session.query(Post).filter(Post.id == post_id).first()
            if post:
                post.view_count += 1
                session.commit()
        except Exception as e:
            session.rollback()
            print(f"更新浏览量失败: {e}")
        finally:
            session.close()
    
    # ===== 评论相关操作 =====
    
    def create_comment(self, content: str, author_id: int, post_id: int, 
                      parent_id: int = None) -> Optional[Comment]:
        """创建评论"""
        session = self.get_session()
        try:
            comment = Comment(
                content=content,
                author_id=author_id,
                post_id=post_id,
                parent_id=parent_id
            )
            session.add(comment)
            session.commit()
            session.refresh(comment)
            print(f"创建评论成功: {comment}")
            return comment
        except Exception as e:
            session.rollback()
            print(f"创建评论失败: {e}")
            return None
        finally:
            session.close()
    
    def get_post_comments(self, post_id: int) -> List[Comment]:
        """获取文章的所有评论"""
        session = self.get_session()
        try:
            comments = session.query(Comment).filter(
                Comment.post_id == post_id,
                Comment.is_approved == True
            ).order_by(Comment.created_at.asc()).all()
            return comments
        finally:
            session.close()
    
    def get_comment_replies(self, comment_id: int) -> List[Comment]:
        """获取评论的回复"""
        session = self.get_session()
        try:
            replies = session.query(Comment).filter(
                Comment.parent_id == comment_id,
                Comment.is_approved == True
            ).order_by(Comment.created_at.asc()).all()
            return replies
        finally:
            session.close()
    
    # ===== 统计相关操作 =====
    
    def get_blog_statistics(self) -> dict:
        """获取博客统计信息"""
        session = self.get_session()
        try:
            stats = {}
            
            # 基本统计
            stats['users_count'] = session.query(User).count()
            stats['posts_count'] = session.query(Post).count()
            stats['published_posts_count'] = session.query(Post).filter(Post.is_published == True).count()
            stats['comments_count'] = session.query(Comment).count()
            stats['categories_count'] = session.query(Category).count()
            stats['tags_count'] = session.query(Tag).count()
            
            # 总浏览量
            total_views = session.query(func.sum(Post.view_count)).scalar() or 0
            stats['total_views'] = total_views
            
            return stats
        finally:
            session.close()
    
    def get_popular_posts(self, limit: int = 5) -> List[Post]:
        """获取热门文章（按浏览量）"""
        session = self.get_session()
        try:
            posts = session.query(Post).filter(
                Post.is_published == True
            ).order_by(Post.view_count.desc()).limit(limit).all()
            return posts
        finally:
            session.close()
    
    def get_recent_comments(self, limit: int = 10) -> List[Comment]:
        """获取最新评论"""
        session = self.get_session()
        try:
            comments = session.query(Comment).filter(
                Comment.is_approved == True
            ).order_by(Comment.created_at.desc()).limit(limit).all()
            return comments
        finally:
            session.close()

def test_blog_database():
    """测试博客数据库功能"""
    print("=== 博客数据库测试 ===\n")
    
    # 删除旧数据库
    db_file = "blog_test.db"
    if os.path.exists(db_file):
        os.remove(db_file)
    
    # 创建数据库实例
    blog_db = BlogDatabase(f"sqlite:///{db_file}")
    blog_db.create_tables()
    
    # 1. 创建用户
    print("1. 创建用户")
    user1 = blog_db.create_user("alice", "alice@example.com", "hashed_password_1")
    user2 = blog_db.create_user("bob", "bob@example.com", "hashed_password_2")
    user3 = blog_db.create_user("charlie", "charlie@example.com", "hashed_password_3")
    print()
    
    # 2. 创建分类
    print("2. 创建分类")
    cat1 = blog_db.create_category("技术", "技术相关文章")
    cat2 = blog_db.create_category("生活", "生活感悟和经验分享")
    cat3 = blog_db.create_category("读书", "读书笔记和书评")
    print()
    
    # 3. 创建文章
    print("3. 创建文章")
    post1 = blog_db.create_post(
        "Python Web开发入门",
        "这是一篇关于Python Web开发的入门教程...",
        user1.id,
        cat1.id,
        "Python Web开发基础知识",
        ["Python", "Web开发", "FastAPI"]
    )
    
    post2 = blog_db.create_post(
        "数据库设计最佳实践",
        "本文介绍数据库设计的最佳实践...",
        user1.id,
        cat1.id,
        "数据库设计指南",
        ["数据库", "设计", "最佳实践"]
    )
    
    post3 = blog_db.create_post(
        "我的编程学习之路",
        "分享我学习编程的经历和心得...",
        user2.id,
        cat2.id,
        "编程学习经验分享",
        ["学习", "编程", "经验"]
    )
    
    # 发布文章
    if post1 and post2 and post3:
        session = blog_db.get_session()
        try:
            post1_obj = session.query(Post).filter(Post.id == post1.id).first()
            post2_obj = session.query(Post).filter(Post.id == post2.id).first()
            post3_obj = session.query(Post).filter(Post.id == post3.id).first()
            
            if post1_obj:
                post1_obj.is_published = True
            if post2_obj:
                post2_obj.is_published = True
            if post3_obj:
                post3_obj.is_published = True
            
            session.commit()
            print("文章发布成功")
        finally:
            session.close()
    print()
    
    # 4. 创建评论
    print("4. 创建评论")
    if post1:
        comment1 = blog_db.create_comment("很好的教程，学到了很多！", user2.id, post1.id)
        comment2 = blog_db.create_comment("感谢分享，期待更多内容", user3.id, post1.id)
        
        # 创建回复
        if comment1:
            reply1 = blog_db.create_comment("谢谢支持！", user1.id, post1.id, comment1.id)
    print()
    
    # 5. 测试查询功能
    print("5. 测试查询功能")
    
    # 按作者查询文章
    alice_posts = blog_db.get_posts_by_author(user1.id)
    print(f"Alice的文章数: {len(alice_posts)}")
    
    # 按分类查询文章
    tech_posts = blog_db.get_posts_by_category(cat1.id)
    print(f"技术分类文章数: {len(tech_posts)}")
    
    # 获取已发布文章
    published_posts = blog_db.get_published_posts()
    print(f"已发布文章数: {len(published_posts)}")
    
    # 搜索文章
    search_results = blog_db.search_posts("Python")
    print(f"搜索'Python'的结果: {len(search_results)}篇")
    
    # 获取文章评论
    if post1:
        post_comments = blog_db.get_post_comments(post1.id)
        print(f"文章'{post1.title}'的评论数: {len(post_comments)}")
    print()
    
    # 6. 测试统计功能
    print("6. 统计信息")
    stats = blog_db.get_blog_statistics()
    print(f"用户数: {stats['users_count']}")
    print(f"文章数: {stats['posts_count']}")
    print(f"已发布文章数: {stats['published_posts_count']}")
    print(f"评论数: {stats['comments_count']}")
    print(f"分类数: {stats['categories_count']}")
    print(f"标签数: {stats['tags_count']}")
    print(f"总浏览量: {stats['total_views']}")
    print()
    
    # 7. 测试关系查询
    print("7. 关系查询测试")
    session = blog_db.get_session()
    try:
        # 获取用户及其文章
        user_with_posts = session.query(User).filter(User.id == user1.id).first()
        if user_with_posts:
            print(f"用户 {user_with_posts.username} 的文章:")
            for post in user_with_posts.posts:
                print(f"  - {post.title}")
                print(f"    标签: {[tag.name for tag in post.tags]}")
                print(f"    评论数: {len(post.comments)}")
    finally:
        session.close()
    
    print("\n测试完成！")
    
    # 清理数据库文件
    if os.path.exists(db_file):
        os.remove(db_file)
        print("清理测试数据库文件")

if __name__ == "__main__":
    test_blog_database()