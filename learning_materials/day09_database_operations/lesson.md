# Day 9: 数据库操作（SQLAlchemy）

## 学习目标

- 理解关系型数据库的基本概念
- 掌握SQL基本操作（CRUD）
- 学会使用SQLite进行本地开发
- 掌握SQLAlchemy ORM的使用
- 理解数据库连接和会话管理
- 学会设计数据库表结构

## 1. 数据库基础概念

### 1.1 什么是数据库

数据库是一个有组织的数据集合，用于存储、管理和检索信息。关系型数据库使用表格来组织数据，表格由行和列组成。

### 1.2 关系型数据库的核心概念

- **表（Table）**：存储数据的结构，类似于Excel表格
- **行（Row/Record）**：表中的一条记录
- **列（Column/Field）**：表中的一个字段
- **主键（Primary Key）**：唯一标识每行数据的字段
- **外键（Foreign Key）**：引用其他表主键的字段
- **索引（Index）**：提高查询性能的数据结构

### 1.3 数据库关系类型

- **一对一（One-to-One）**：一个记录对应另一个表的一个记录
- **一对多（One-to-Many）**：一个记录对应另一个表的多个记录
- **多对多（Many-to-Many）**：通过中间表建立的复杂关系

## 2. SQL基础操作

### 2.1 数据定义语言（DDL）

```sql
-- 创建表
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 修改表结构
ALTER TABLE users ADD COLUMN age INTEGER;

-- 删除表
DROP TABLE users;
```

### 2.2 数据操作语言（DML）

```sql
-- 插入数据
INSERT INTO users (name, email, age) VALUES ('张三', 'zhangsan@example.com', 25);

-- 查询数据
SELECT * FROM users;
SELECT name, email FROM users WHERE age > 20;

-- 更新数据
UPDATE users SET age = 26 WHERE name = '张三';

-- 删除数据
DELETE FROM users WHERE id = 1;
```

### 2.3 数据查询语言（DQL）

```sql
-- 条件查询
SELECT * FROM users WHERE age BETWEEN 20 AND 30;

-- 排序
SELECT * FROM users ORDER BY created_at DESC;

-- 分组统计
SELECT age, COUNT(*) FROM users GROUP BY age;

-- 连接查询
SELECT u.name, p.title 
FROM users u 
JOIN posts p ON u.id = p.author_id;
```

## 3. SQLite入门

### 3.1 为什么选择SQLite

SQLite是一个轻量级的关系型数据库：

- **无服务器**：不需要单独的数据库服务器
- **零配置**：不需要复杂的安装和配置
- **跨平台**：支持所有主流操作系统
- **自包含**：整个数据库存储在单个文件中
- **事务支持**：支持ACID事务

### 3.2 Python中使用SQLite

```python
import sqlite3
from datetime import datetime

# 连接数据库
conn = sqlite3.connect('example.db')
cursor = conn.cursor()

# 创建表
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# 插入数据
cursor.execute(
    "INSERT INTO users (name, email) VALUES (?, ?)",
    ("张三", "zhangsan@example.com")
)

# 查询数据
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

for row in rows:
    print(row)

# 提交事务并关闭连接
conn.commit()
conn.close()
```

### 3.3 使用上下文管理器

```python
import sqlite3

def create_user(name, email):
    with sqlite3.connect('example.db') as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )
        return cursor.lastrowid
```

## 4. SQLAlchemy ORM简介

### 4.1 什么是ORM

ORM（Object-Relational Mapping）是一种编程技术，用于在面向对象编程语言和关系型数据库之间建立映射关系。

**ORM的优势**：
- 使用Python对象操作数据库
- 自动处理SQL语句生成
- 提供数据验证和类型转换
- 支持数据库迁移
- 提高开发效率

### 4.2 SQLAlchemy架构

SQLAlchemy分为两个主要部分：
- **Core**：提供底层数据库抽象
- **ORM**：提供高级对象关系映射

### 4.3 安装SQLAlchemy

```bash
pip install sqlalchemy
```

## 5. SQLAlchemy模型定义

### 5.1 基本模型定义

```python
from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.sql import func

# 创建基础模型类
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}')>"
```

### 5.2 字段类型和约束

```python
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Float, ForeignKey

class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)  # 必填字段
    content = Column(Text)  # 长文本
    view_count = Column(Integer, default=0)  # 默认值
    price = Column(Float)  # 浮点数
    is_published = Column(Boolean, default=False)  # 布尔值
    created_at = Column(DateTime, default=func.now())  # 时间戳
    author_id = Column(Integer, ForeignKey('users.id'))  # 外键
```

### 5.3 建立表关系

```python
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    
    # 一对多关系
    posts = relationship("Post", back_populates="author")

class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    author_id = Column(Integer, ForeignKey('users.id'))
    
    # 多对一关系
    author = relationship("User", back_populates="posts")
```

### 5.4 多对多关系

```python
from sqlalchemy import Table

# 关联表
post_tag_association = Table(
    'post_tags',
    Base.metadata,
    Column('post_id', Integer, ForeignKey('posts.id')),
    Column('tag_id', Integer, ForeignKey('tags.id'))
)

class Post(Base):
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    
    # 多对多关系
    tags = relationship("Tag", secondary=post_tag_association, back_populates="posts")

class Tag(Base):
    __tablename__ = 'tags'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    
    # 多对多关系
    posts = relationship("Post", secondary=post_tag_association, back_populates="tags")
```

## 6. 数据库连接和会话管理

### 6.1 创建数据库引擎

```python
from sqlalchemy import create_engine

# SQLite数据库
engine = create_engine('sqlite:///example.db', echo=True)

# PostgreSQL数据库
# engine = create_engine('postgresql://user:password@localhost/dbname')

# MySQL数据库
# engine = create_engine('mysql://user:password@localhost/dbname')
```

### 6.2 创建表

```python
# 创建所有表
Base.metadata.create_all(engine)

# 删除所有表
Base.metadata.drop_all(engine)
```

### 6.3 会话管理

```python
from sqlalchemy.orm import sessionmaker

# 创建会话类
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建会话实例
session = SessionLocal()

try:
    # 数据库操作
    pass
finally:
    session.close()

# 使用上下文管理器
def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
```

## 7. CRUD操作

### 7.1 创建（Create）

```python
# 创建单个对象
user = User(name="张三", email="zhangsan@example.com")
session.add(user)
session.commit()

# 批量创建
users = [
    User(name="李四", email="lisi@example.com"),
    User(name="王五", email="wangwu@example.com")
]
session.add_all(users)
session.commit()
```

### 7.2 查询（Read）

```python
# 查询所有记录
users = session.query(User).all()

# 根据主键查询
user = session.query(User).get(1)

# 条件查询
user = session.query(User).filter(User.name == "张三").first()

# 复杂条件
from sqlalchemy import and_, or_

users = session.query(User).filter(
    and_(
        User.is_active == True,
        User.name.like("%张%")
    )
).all()

# 排序和分页
users = session.query(User).order_by(User.created_at.desc()).limit(10).offset(0).all()
```

### 7.3 更新（Update）

```python
# 更新单个对象
user = session.query(User).filter(User.id == 1).first()
if user:
    user.name = "张三（更新）"
    session.commit()

# 批量更新
session.query(User).filter(User.is_active == False).update({"is_active": True})
session.commit()
```

### 7.4 删除（Delete）

```python
# 删除单个对象
user = session.query(User).filter(User.id == 1).first()
if user:
    session.delete(user)
    session.commit()

# 批量删除
session.query(User).filter(User.is_active == False).delete()
session.commit()
```

## 8. 复杂查询

### 8.1 关联查询

```python
# 内连接
results = session.query(User, Post).join(Post).all()

# 左连接
results = session.query(User).outerjoin(Post).all()

# 预加载关联对象
from sqlalchemy.orm import joinedload

users = session.query(User).options(joinedload(User.posts)).all()
```

### 8.2 聚合查询

```python
from sqlalchemy import func

# 统计
user_count = session.query(func.count(User.id)).scalar()

# 分组统计
results = session.query(
    User.is_active,
    func.count(User.id)
).group_by(User.is_active).all()

# 子查询
subquery = session.query(func.count(Post.id)).filter(Post.author_id == User.id).as_scalar()
users_with_post_count = session.query(User, subquery.label('post_count')).all()
```

### 8.3 原生SQL查询

```python
# 执行原生SQL
result = session.execute("SELECT * FROM users WHERE name LIKE :name", {"name": "%张%"})
rows = result.fetchall()

# 使用text()
from sqlalchemy import text

result = session.execute(
    text("SELECT * FROM users WHERE created_at > :date"),
    {"date": "2024-01-01"}
)
```

## 9. 事务管理

### 9.1 基本事务

```python
try:
    # 开始事务
    user = User(name="测试用户", email="test@example.com")
    session.add(user)
    
    post = Post(title="测试文章", author_id=user.id)
    session.add(post)
    
    # 提交事务
    session.commit()
except Exception as e:
    # 回滚事务
    session.rollback()
    print(f"事务失败: {e}")
```

### 9.2 使用上下文管理器

```python
from contextlib import contextmanager

@contextmanager
def database_transaction():
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()

# 使用
with database_transaction() as session:
    user = User(name="事务用户", email="transaction@example.com")
    session.add(user)
```

## 10. 数据库迁移

### 10.1 使用Alembic

Alembic是SQLAlchemy的数据库迁移工具：

```bash
pip install alembic

# 初始化迁移环境
alembic init alembic

# 生成迁移文件
alembic revision --autogenerate -m "Create users table"

# 执行迁移
alembic upgrade head

# 回滚迁移
alembic downgrade -1
```

### 10.2 迁移脚本示例

```python
"""Create users table

Revision ID: 001
Revises: 
Create Date: 2024-01-01 10:00:00.000000

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers
revision = '001'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email')
    )

def downgrade():
    op.drop_table('users')
```

## 11. 最佳实践

### 11.1 模型设计原则

```python
class BaseModel(Base):
    """基础模型类"""
    __abstract__ = True
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

class User(BaseModel):
    __tablename__ = 'users'
    
    name = Column(String(100), nullable=False, comment="用户姓名")
    email = Column(String(255), unique=True, nullable=False, comment="邮箱地址")
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
```

### 11.2 查询优化

```python
# 使用索引
class User(Base):
    __tablename__ = 'users'
    
    email = Column(String(255), unique=True, nullable=False, index=True)

# 预加载关联数据
from sqlalchemy.orm import selectinload

users = session.query(User).options(selectinload(User.posts)).all()

# 只查询需要的字段
user_names = session.query(User.name).all()
```

### 11.3 连接池配置

```python
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    'sqlite:///example.db',
    poolclass=QueuePool,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True
)
```

## 12. 实践示例：任务管理系统

让我们创建一个完整的任务管理系统数据库：

```python
from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    created_at = Column(DateTime, default=func.now())
    
    tasks = relationship("Task", back_populates="user")

class Task(Base):
    __tablename__ = 'tasks'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    completed = Column(Boolean, default=False)
    priority = Column(Integer, default=1)
    user_id = Column(Integer, ForeignKey('users.id'))
    created_at = Column(DateTime, default=func.now())
    
    user = relationship("User", back_populates="tasks")

# 数据库管理类
class TaskManager:
    def __init__(self, database_url="sqlite:///tasks.db"):
        self.engine = create_engine(database_url)
        self.SessionLocal = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)
    
    def create_user(self, username, email):
        session = self.SessionLocal()
        try:
            user = User(username=username, email=email)
            session.add(user)
            session.commit()
            session.refresh(user)
            return user
        finally:
            session.close()
    
    def create_task(self, title, description, user_id, priority=1):
        session = self.SessionLocal()
        try:
            task = Task(
                title=title,
                description=description,
                user_id=user_id,
                priority=priority
            )
            session.add(task)
            session.commit()
            session.refresh(task)
            return task
        finally:
            session.close()
    
    def get_user_tasks(self, user_id):
        session = self.SessionLocal()
        try:
            tasks = session.query(Task).filter(Task.user_id == user_id).all()
            return tasks
        finally:
            session.close()
```

## 13. 总结

本节课我们学习了：

1. **数据库基础概念**：表、行、列、主键、外键、关系类型
2. **SQL基础操作**：DDL、DML、DQL语句
3. **SQLite使用**：轻量级数据库的优势和Python集成
4. **SQLAlchemy ORM**：模型定义、关系建立、会话管理
5. **CRUD操作**：增删改查的完整实现
6. **复杂查询**：关联查询、聚合查询、子查询
7. **事务管理**：确保数据一致性
8. **最佳实践**：模型设计、查询优化、连接池配置

## 14. 练习作业

完成`examples/module-09/projects/blog_db`目录下的练习项目：

1. 设计完整的博客数据库结构
2. 实现用户、文章、评论、分类、标签等模型
3. 建立正确的表关系
4. 实现所有CRUD操作
5. 编写复杂查询和统计功能

## 15. 扩展学习

- 学习数据库性能优化技巧
- 了解数据库索引设计原则
- 学习数据库备份和恢复
- 探索NoSQL数据库（MongoDB、Redis）
- 学习数据库连接池和缓存策略

## 16. 参考资源

- [SQLAlchemy官方文档](https://docs.sqlalchemy.org/)
- [SQLite官方文档](https://www.sqlite.org/docs.html)
- [SQL教程](https://www.w3schools.com/sql/)
- [数据库设计最佳实践](https://www.sqlstyle.guide/)