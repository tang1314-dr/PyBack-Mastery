"""
SQLAlchemy CRUD操作示例
演示使用SQLAlchemy进行增删改查操作和复杂查询

CRUD代表：
- Create: 创建/插入数据
- Read: 读取/查询数据  
- Update: 更新数据
- Delete: 删除数据

安装依赖：
pip install sqlalchemy

运行方式：
python 03_crud_operations.py
"""

from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime, Text, ForeignKey, and_, or_, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime, timedelta
from typing import List, Optional, Dict
import os

# 使用前面定义的模型（简化版）
Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    age = Column(Integer)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=func.now())
    
    tasks = relationship("Task", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.id}, name='{self.name}')>"

class Task(Base):
    __tablename__ = 'tasks'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    completed = Column(Boolean, default=False)
    priority = Column(Integer, default=1)
    user_id = Column(Integer, ForeignKey('users.id'))
    created_at = Column(DateTime, default=func.now())
    due_date = Column(DateTime)
    
    user = relationship("User", back_populates="tasks")
    
    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}')>"

class TaskCRUD:
    """任务CRUD操作类"""
    
    def __init__(self, database_url: str = "sqlite:///crud_demo.db"):
        self.engine = create_engine(database_url, echo=False)
        self.SessionLocal = sessionmaker(bind=self.engine)
        Base.metadata.create_all(self.engine)
    
    def get_session(self):
        """获取数据库会话"""
        return self.SessionLocal()
    
    # ===== CREATE 操作 =====
    
    def create_user(self, name: str, email: str, age: int = None) -> User:
        """创建用户"""
        session = self.get_session()
        try:
            user = User(name=name, email=email, age=age)
            session.add(user)
            session.commit()
            session.refresh(user)  # 刷新对象以获取数据库生成的ID
            print(f"创建用户成功: {user}")
            return user
        except Exception as e:
            session.rollback()
            print(f"创建用户失败: {e}")
            return None
        finally:
            session.close()
    
    def create_task(self, title: str, description: str = None, user_id: int = None, 
                   priority: int = 1, due_date: datetime = None) -> Task:
        """创建任务"""
        session = self.get_session()
        try:
            task = Task(
                title=title,
                description=description,
                user_id=user_id,
                priority=priority,
                due_date=due_date
            )
            session.add(task)
            session.commit()
            session.refresh(task)
            print(f"创建任务成功: {task}")
            return task
        except Exception as e:
            session.rollback()
            print(f"创建任务失败: {e}")
            return None
        finally:
            session.close()
    
    def create_multiple_tasks(self, tasks_data: List[Dict]) -> List[Task]:
        """批量创建任务"""
        session = self.get_session()
        try:
            tasks = []
            for task_data in tasks_data:
                task = Task(**task_data)
                tasks.append(task)
            
            session.add_all(tasks)
            session.commit()
            
            for task in tasks:
                session.refresh(task)
            
            print(f"批量创建 {len(tasks)} 个任务成功")
            return tasks
        except Exception as e:
            session.rollback()
            print(f"批量创建任务失败: {e}")
            return []
        finally:
            session.close()
    
    # ===== READ 操作 =====
    
    def get_user_by_id(self, user_id: int) -> Optional[User]:
        """根据ID获取用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.id == user_id).first()
            return user
        finally:
            session.close()
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """根据邮箱获取用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.email == email).first()
            return user
        finally:
            session.close()
    
    def get_all_users(self, active_only: bool = True) -> List[User]:
        """获取所有用户"""
        session = self.get_session()
        try:
            query = session.query(User)
            if active_only:
                query = query.filter(User.is_active == True)
            return query.all()
        finally:
            session.close()
    
    def get_users_with_pagination(self, page: int = 1, per_page: int = 10) -> Dict:
        """分页获取用户"""
        session = self.get_session()
        try:
            offset = (page - 1) * per_page
            
            total = session.query(User).count()
            users = session.query(User).offset(offset).limit(per_page).all()
            
            return {
                'users': users,
                'total': total,
                'page': page,
                'per_page': per_page,
                'pages': (total + per_page - 1) // per_page
            }
        finally:
            session.close()
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """根据ID获取任务"""
        session = self.get_session()
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            return task
        finally:
            session.close()
    
    def get_tasks_by_user(self, user_id: int) -> List[Task]:
        """获取用户的所有任务"""
        session = self.get_session()
        try:
            tasks = session.query(Task).filter(Task.user_id == user_id).all()
            return tasks
        finally:
            session.close()
    
    def get_tasks_by_status(self, completed: bool) -> List[Task]:
        """根据完成状态获取任务"""
        session = self.get_session()
        try:
            tasks = session.query(Task).filter(Task.completed == completed).all()
            return tasks
        finally:
            session.close()
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """搜索任务"""
        session = self.get_session()
        try:
            tasks = session.query(Task).filter(
                or_(
                    Task.title.contains(keyword),
                    Task.description.contains(keyword)
                )
            ).all()
            return tasks
        finally:
            session.close()
    
    def get_tasks_with_filters(self, user_id: int = None, completed: bool = None, 
                              priority: int = None, due_soon: bool = False) -> List[Task]:
        """使用多个条件筛选任务"""
        session = self.get_session()
        try:
            query = session.query(Task)
            
            # 按用户筛选
            if user_id is not None:
                query = query.filter(Task.user_id == user_id)
            
            # 按完成状态筛选
            if completed is not None:
                query = query.filter(Task.completed == completed)
            
            # 按优先级筛选
            if priority is not None:
                query = query.filter(Task.priority == priority)
            
            # 筛选即将到期的任务
            if due_soon:
                next_week = datetime.now() + timedelta(days=7)
                query = query.filter(
                    and_(
                        Task.due_date.isnot(None),
                        Task.due_date <= next_week,
                        Task.completed == False
                    )
                )
            
            return query.order_by(Task.priority.desc(), Task.created_at.desc()).all()
        finally:
            session.close()
    
    # ===== UPDATE 操作 =====
    
    def update_user(self, user_id: int, **kwargs) -> bool:
        """更新用户信息"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"用户 {user_id} 不存在")
                return False
            
            # 更新字段
            for key, value in kwargs.items():
                if hasattr(user, key):
                    setattr(user, key, value)
            
            session.commit()
            print(f"更新用户 {user_id} 成功")
            return True
        except Exception as e:
            session.rollback()
            print(f"更新用户失败: {e}")
            return False
        finally:
            session.close()
    
    def update_task(self, task_id: int, **kwargs) -> bool:
        """更新任务"""
        session = self.get_session()
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            if not task:
                print(f"任务 {task_id} 不存在")
                return False
            
            # 更新字段
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            
            session.commit()
            print(f"更新任务 {task_id} 成功")
            return True
        except Exception as e:
            session.rollback()
            print(f"更新任务失败: {e}")
            return False
        finally:
            session.close()
    
    def mark_task_completed(self, task_id: int) -> bool:
        """标记任务为已完成"""
        return self.update_task(task_id, completed=True)
    
    def batch_update_tasks(self, task_ids: List[int], **kwargs) -> int:
        """批量更新任务"""
        session = self.get_session()
        try:
            updated_count = session.query(Task).filter(
                Task.id.in_(task_ids)
            ).update(kwargs, synchronize_session=False)
            
            session.commit()
            print(f"批量更新 {updated_count} 个任务成功")
            return updated_count
        except Exception as e:
            session.rollback()
            print(f"批量更新任务失败: {e}")
            return 0
        finally:
            session.close()
    
    # ===== DELETE 操作 =====
    
    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                print(f"用户 {user_id} 不存在")
                return False
            
            session.delete(user)
            session.commit()
            print(f"删除用户 {user_id} 成功")
            return True
        except Exception as e:
            session.rollback()
            print(f"删除用户失败: {e}")
            return False
        finally:
            session.close()
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        session = self.get_session()
        try:
            task = session.query(Task).filter(Task.id == task_id).first()
            if not task:
                print(f"任务 {task_id} 不存在")
                return False
            
            session.delete(task)
            session.commit()
            print(f"删除任务 {task_id} 成功")
            return True
        except Exception as e:
            session.rollback()
            print(f"删除任务失败: {e}")
            return False
        finally:
            session.close()
    
    def delete_completed_tasks(self) -> int:
        """删除所有已完成的任务"""
        session = self.get_session()
        try:
            deleted_count = session.query(Task).filter(
                Task.completed == True
            ).delete(synchronize_session=False)
            
            session.commit()
            print(f"删除 {deleted_count} 个已完成任务")
            return deleted_count
        except Exception as e:
            session.rollback()
            print(f"删除已完成任务失败: {e}")
            return 0
        finally:
            session.close()
    
    # ===== 复杂查询操作 =====
    
    def get_user_task_statistics(self, user_id: int) -> Dict:
        """获取用户任务统计"""
        session = self.get_session()
        try:
            user = session.query(User).filter(User.id == user_id).first()
            if not user:
                return {}
            
            total_tasks = session.query(Task).filter(Task.user_id == user_id).count()
            completed_tasks = session.query(Task).filter(
                and_(Task.user_id == user_id, Task.completed == True)
            ).count()
            
            # 按优先级统计
            priority_stats = session.query(
                Task.priority, func.count(Task.id)
            ).filter(Task.user_id == user_id).group_by(Task.priority).all()
            
            return {
                'user_name': user.name,
                'total_tasks': total_tasks,
                'completed_tasks': completed_tasks,
                'pending_tasks': total_tasks - completed_tasks,
                'completion_rate': (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0,
                'priority_distribution': dict(priority_stats)
            }
        finally:
            session.close()
    
    def get_overdue_tasks(self) -> List[Task]:
        """获取过期任务"""
        session = self.get_session()
        try:
            now = datetime.now()
            overdue_tasks = session.query(Task).filter(
                and_(
                    Task.due_date < now,
                    Task.completed == False
                )
            ).order_by(Task.due_date.asc()).all()
            
            return overdue_tasks
        finally:
            session.close()
    
    def get_top_users_by_task_count(self, limit: int = 5) -> List[Dict]:
        """获取任务数最多的用户"""
        session = self.get_session()
        try:
            results = session.query(
                User.name,
                func.count(Task.id).label('task_count')
            ).join(Task).group_by(User.id, User.name).order_by(
                func.count(Task.id).desc()
            ).limit(limit).all()
            
            return [{'name': name, 'task_count': count} for name, count in results]
        finally:
            session.close()

def demonstrate_crud_operations():
    """演示CRUD操作"""
    print("=== SQLAlchemy CRUD 操作演示 ===\n")
    
    # 删除旧数据库
    db_file = "crud_demo.db"
    if os.path.exists(db_file):
        os.remove(db_file)
    
    crud = TaskCRUD()
    
    # ===== CREATE 演示 =====
    print("1. CREATE 操作演示")
    
    # 创建用户
    user1 = crud.create_user("张三", "zhangsan@example.com", 25)
    user2 = crud.create_user("李四", "lisi@example.com", 30)
    user3 = crud.create_user("王五", "wangwu@example.com", 28)
    
    # 创建任务
    task1 = crud.create_task(
        "学习SQLAlchemy",
        "掌握SQLAlchemy ORM的使用",
        user1.id,
        priority=5,
        due_date=datetime.now() + timedelta(days=7)
    )
    
    task2 = crud.create_task(
        "构建API",
        "使用FastAPI构建RESTful API",
        user1.id,
        priority=4
    )
    
    # 批量创建任务
    tasks_data = [
        {"title": "数据库设计", "user_id": user2.id, "priority": 3},
        {"title": "前端开发", "user_id": user2.id, "priority": 2},
        {"title": "测试编写", "user_id": user3.id, "priority": 4},
    ]
    batch_tasks = crud.create_multiple_tasks(tasks_data)
    print()
    
    # ===== READ 演示 =====
    print("2. READ 操作演示")
    
    # 获取单个用户
    user = crud.get_user_by_id(user1.id)
    print(f"获取用户: {user}")
    
    # 获取所有用户
    all_users = crud.get_all_users()
    print(f"所有用户数量: {len(all_users)}")
    
    # 分页获取用户
    page_result = crud.get_users_with_pagination(page=1, per_page=2)
    print(f"分页结果: 第{page_result['page']}页，共{page_result['pages']}页")
    
    # 获取用户任务
    user_tasks = crud.get_tasks_by_user(user1.id)
    print(f"用户 {user1.name} 的任务数: {len(user_tasks)}")
    
    # 搜索任务
    search_results = crud.search_tasks("学习")
    print(f"搜索'学习'的结果: {len(search_results)}个")
    
    # 复杂筛选
    high_priority_tasks = crud.get_tasks_with_filters(priority=4, completed=False)
    print(f"高优先级未完成任务: {len(high_priority_tasks)}个")
    print()
    
    # ===== UPDATE 演示 =====
    print("3. UPDATE 操作演示")
    
    # 更新用户
    crud.update_user(user1.id, age=26, name="张三（更新）")
    
    # 更新任务
    crud.update_task(task1.id, description="深入学习SQLAlchemy ORM和查询优化")
    
    # 标记任务完成
    crud.mark_task_completed(task2.id)
    
    # 批量更新
    if batch_tasks:
        task_ids = [task.id for task in batch_tasks[:2]]
        crud.batch_update_tasks(task_ids, priority=5)
    print()
    
    # ===== DELETE 演示 =====
    print("4. DELETE 操作演示")
    
    # 删除任务
    if batch_tasks:
        crud.delete_task(batch_tasks[-1].id)
    
    # 删除已完成任务
    crud.delete_completed_tasks()
    print()
    
    # ===== 复杂查询演示 =====
    print("5. 复杂查询演示")
    
    # 用户统计
    stats = crud.get_user_task_statistics(user1.id)
    if stats:
        print(f"用户 {stats['user_name']} 的统计:")
        print(f"  总任务: {stats['total_tasks']}")
        print(f"  完成率: {stats['completion_rate']:.1f}%")
        print(f"  优先级分布: {stats['priority_distribution']}")
    
    # 获取任务数最多的用户
    top_users = crud.get_top_users_by_task_count(3)
    print("任务数最多的用户:")
    for user_info in top_users:
        print(f"  {user_info['name']}: {user_info['task_count']}个任务")
    
    # 获取过期任务
    overdue_tasks = crud.get_overdue_tasks()
    print(f"过期任务数: {len(overdue_tasks)}")
    print()
    
    print("CRUD操作演示完成！")
    
    # 清理数据库文件
    if os.path.exists(db_file):
        os.remove(db_file)
        print("清理数据库文件")

if __name__ == "__main__":
    demonstrate_crud_operations()