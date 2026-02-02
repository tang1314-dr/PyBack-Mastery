"""
SQLAlchemy模型定义示例
演示如何使用SQLAlchemy定义数据模型、创建表和建立关系

SQLAlchemy是Python最流行的ORM（对象关系映射）框架，
它提供了高级的数据库抽象层，让我们可以用Python对象来操作数据库。

安装依赖：
pip install sqlalchemy

运行方式：
python 02_sqlalchemy_models.py
"""

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.sql import func
from datetime import datetime
import os

# 创建基础模型类
Base = declarative_base()

# 多对多关系的关联表
user_task_association = Table(
    'user_tasks',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id'), primary_key=True),
    Column('task_id', Integer, ForeignKey('tasks.id'), primary_key=True),
    Column('assigned_at', DateTime, default=func.now())
)

class User(Base):
    """用户模型"""
    __tablename__ = 'users'
    
    # 主键
    id = Column(Integer, primary_key=True, autoincrement=True)
    
    # 基本字段
    name = Column(String(100), nullable=False, comment="用户姓名")
    email = Column(String(255), unique=True, nullable=False, comment="邮箱地址")
    password_hash = Column(String(255), comment="密码哈希")
    is_active = Column(Boolean, default=True, comment="是否激活")
    
    # 时间戳
    created_at = Column(DateTime, default=func.now(), comment="创建时间")
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), comment="更新时间")
    
    # 关系定义
    # 一对多：用户创建的任务
    created_tasks = relationship("Task", back_populates="creator", foreign_keys="Task.creator_id")
    
    # 多对多：用户分配的任务
    assigned_tasks = relationship(
        "Task",
        secondary=user_task_association,
        back_populates="assignees"
    )
    
    # 一对多：用户的项目
    projects = relationship("Project", back_populates="owner")
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}', email='{self.email}')>"
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Project(Base):
    """项目模型"""
    __tablename__ = 'projects'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(200), nullable=False, comment="项目名称")
    description = Column(Text, comment="项目描述")
    status = Column(String(50), default='active', comment="项目状态")
    
    # 外键
    owner_id = Column(Integer, ForeignKey('users.id'), nullable=False, comment="项目负责人ID")
    
    # 时间戳
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    
    # 关系定义
    owner = relationship("User", back_populates="projects")
    tasks = relationship("Task", back_populates="project")
    
    def __repr__(self):
        return f"<Project(id={self.id}, name='{self.name}', status='{self.status}')>"

class Task(Base):
    """任务模型"""
    __tablename__ = 'tasks'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False, comment="任务标题")
    description = Column(Text, comment="任务描述")
    status = Column(String(50), default='pending', comment="任务状态")
    priority = Column(Integer, default=1, comment="优先级(1-5)")
    completed = Column(Boolean, default=False, comment="是否完成")
    
    # 外键
    creator_id = Column(Integer, ForeignKey('users.id'), nullable=False, comment="创建者ID")
    project_id = Column(Integer, ForeignKey('projects.id'), comment="所属项目ID")
    
    # 时间戳
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())
    due_date = Column(DateTime, comment="截止日期")
    
    # 关系定义
    creator = relationship("User", back_populates="created_tasks", foreign_keys=[creator_id])
    project = relationship("Project", back_populates="tasks")
    
    # 多对多：任务的执行者
    assignees = relationship(
        "User",
        secondary=user_task_association,
        back_populates="assigned_tasks"
    )
    
    # 一对多：任务的评论
    comments = relationship("TaskComment", back_populates="task")
    
    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', status='{self.status}')>"
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'status': self.status,
            'priority': self.priority,
            'completed': self.completed,
            'creator_id': self.creator_id,
            'project_id': self.project_id,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'due_date': self.due_date.isoformat() if self.due_date else None
        }

class TaskComment(Base):
    """任务评论模型"""
    __tablename__ = 'task_comments'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    content = Column(Text, nullable=False, comment="评论内容")
    
    # 外键
    task_id = Column(Integer, ForeignKey('tasks.id'), nullable=False, comment="任务ID")
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False, comment="评论者ID")
    
    # 时间戳
    created_at = Column(DateTime, default=func.now())
    
    # 关系定义
    task = relationship("Task", back_populates="comments")
    user = relationship("User")
    
    def __repr__(self):
        return f"<TaskComment(id={self.id}, task_id={self.task_id}, user_id={self.user_id})>"

class DatabaseManager:
    """数据库管理器"""
    
    def __init__(self, database_url: str = "sqlite:///task_management.db"):
        """初始化数据库连接"""
        self.engine = create_engine(database_url, echo=False)  # echo=True 可以看到SQL语句
        self.SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        
    def create_tables(self):
        """创建所有表"""
        Base.metadata.create_all(bind=self.engine)
        print("数据库表创建完成")
    
    def drop_tables(self):
        """删除所有表"""
        Base.metadata.drop_all(bind=self.engine)
        print("数据库表删除完成")
    
    def get_session(self):
        """获取数据库会话"""
        return self.SessionLocal()
    
    def create_sample_data(self):
        """创建示例数据"""
        session = self.get_session()
        
        try:
            # 创建用户
            user1 = User(name="张三", email="zhangsan@example.com", password_hash="hashed_password_1")
            user2 = User(name="李四", email="lisi@example.com", password_hash="hashed_password_2")
            user3 = User(name="王五", email="wangwu@example.com", password_hash="hashed_password_3")
            
            session.add_all([user1, user2, user3])
            session.flush()  # 获取ID但不提交
            
            # 创建项目
            project1 = Project(
                name="网站重构项目",
                description="重构公司官网，提升用户体验",
                owner_id=user1.id
            )
            project2 = Project(
                name="移动应用开发",
                description="开发公司的移动端应用",
                owner_id=user2.id
            )
            
            session.add_all([project1, project2])
            session.flush()
            
            # 创建任务
            task1 = Task(
                title="设计数据库结构",
                description="设计用户管理和内容管理的数据库表结构",
                priority=5,
                creator_id=user1.id,
                project_id=project1.id
            )
            
            task2 = Task(
                title="实现用户认证",
                description="实现用户注册、登录和权限管理功能",
                priority=4,
                creator_id=user1.id,
                project_id=project1.id
            )
            
            task3 = Task(
                title="UI界面设计",
                description="设计移动应用的用户界面",
                priority=3,
                creator_id=user2.id,
                project_id=project2.id
            )
            
            task4 = Task(
                title="API接口开发",
                description="开发后端API接口",
                priority=4,
                creator_id=user3.id,
                project_id=project2.id,
                completed=True
            )
            
            session.add_all([task1, task2, task3, task4])
            session.flush()
            
            # 分配任务给用户（多对多关系）
            task1.assignees.append(user2)
            task1.assignees.append(user3)
            task2.assignees.append(user2)
            task3.assignees.append(user1)
            task4.assignees.append(user3)
            
            # 添加任务评论
            comment1 = TaskComment(
                content="这个任务需要考虑数据库性能优化",
                task_id=task1.id,
                user_id=user2.id
            )
            
            comment2 = TaskComment(
                content="建议使用JWT进行用户认证",
                task_id=task2.id,
                user_id=user3.id
            )
            
            session.add_all([comment1, comment2])
            
            # 提交所有更改
            session.commit()
            print("示例数据创建完成")
            
        except Exception as e:
            session.rollback()
            print(f"创建示例数据失败: {e}")
        finally:
            session.close()
    
    def demonstrate_queries(self):
        """演示各种查询操作"""
        session = self.get_session()
        
        try:
            print("\n=== 数据库查询演示 ===")
            
            # 1. 基本查询
            print("\n1. 获取所有用户:")
            users = session.query(User).all()
            for user in users:
                print(f"  {user}")
            
            # 2. 条件查询
            print("\n2. 查找活跃用户:")
            active_users = session.query(User).filter(User.is_active == True).all()
            for user in active_users:
                print(f"  {user.name} - {user.email}")
            
            # 3. 关联查询
            print("\n3. 获取用户及其创建的任务:")
            users_with_tasks = session.query(User).join(User.created_tasks).all()
            for user in users_with_tasks:
                print(f"  {user.name} 创建了 {len(user.created_tasks)} 个任务")
                for task in user.created_tasks:
                    print(f"    - {task.title}")
            
            # 4. 复杂查询
            print("\n4. 获取高优先级未完成任务:")
            high_priority_tasks = session.query(Task).filter(
                Task.priority >= 4,
                Task.completed == False
            ).order_by(Task.priority.desc()).all()
            
            for task in high_priority_tasks:
                print(f"  [{task.priority}] {task.title} - 创建者: {task.creator.name}")
            
            # 5. 聚合查询
            print("\n5. 统计信息:")
            total_users = session.query(User).count()
            total_tasks = session.query(Task).count()
            completed_tasks = session.query(Task).filter(Task.completed == True).count()
            
            print(f"  总用户数: {total_users}")
            print(f"  总任务数: {total_tasks}")
            print(f"  已完成任务: {completed_tasks}")
            print(f"  完成率: {(completed_tasks/total_tasks*100):.1f}%")
            
            # 6. 多对多关系查询
            print("\n6. 用户分配的任务:")
            for user in users:
                assigned_count = len(user.assigned_tasks)
                if assigned_count > 0:
                    print(f"  {user.name} 被分配了 {assigned_count} 个任务:")
                    for task in user.assigned_tasks:
                        print(f"    - {task.title}")
            
            # 7. 子查询
            print("\n7. 有任务的项目:")
            projects_with_tasks = session.query(Project).filter(
                Project.id.in_(
                    session.query(Task.project_id).distinct()
                )
            ).all()
            
            for project in projects_with_tasks:
                task_count = len(project.tasks)
                print(f"  {project.name} - {task_count} 个任务 - 负责人: {project.owner.name}")
            
        except Exception as e:
            print(f"查询演示失败: {e}")
        finally:
            session.close()

def demonstrate_sqlalchemy():
    """演示SQLAlchemy的使用"""
    print("=== SQLAlchemy ORM 演示 ===")
    
    # 删除旧的数据库文件
    db_file = "task_management.db"
    if os.path.exists(db_file):
        os.remove(db_file)
    
    # 创建数据库管理器
    db_manager = DatabaseManager()
    
    # 创建表
    db_manager.create_tables()
    
    # 创建示例数据
    db_manager.create_sample_data()
    
    # 演示查询操作
    db_manager.demonstrate_queries()
    
    print("\n=== 模型关系演示 ===")
    session = db_manager.get_session()
    
    try:
        # 演示对象关系
        user = session.query(User).filter(User.name == "张三").first()
        if user:
            print(f"\n用户 {user.name} 的详细信息:")
            print(f"  创建的任务数: {len(user.created_tasks)}")
            print(f"  分配的任务数: {len(user.assigned_tasks)}")
            print(f"  拥有的项目数: {len(user.projects)}")
            
            # 访问关联对象
            if user.projects:
                project = user.projects[0]
                print(f"  第一个项目: {project.name}")
                print(f"    项目任务数: {len(project.tasks)}")
                
                if project.tasks:
                    task = project.tasks[0]
                    print(f"    第一个任务: {task.title}")
                    print(f"      任务执行者: {[assignee.name for assignee in task.assignees]}")
                    print(f"      任务评论数: {len(task.comments)}")
    
    finally:
        session.close()
    
    print("\n演示完成！")
    
    # 清理数据库文件
    if os.path.exists(db_file):
        os.remove(db_file)
        print("清理数据库文件")

if __name__ == "__main__":
    demonstrate_sqlalchemy()