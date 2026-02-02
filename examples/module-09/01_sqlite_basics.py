"""
SQLite基础操作示例
演示如何使用Python的sqlite3模块进行基本的数据库操作

SQLite是一个轻量级的关系型数据库，非常适合开发和测试环境。
不需要单独安装数据库服务器，数据存储在单个文件中。

运行方式：
python 01_sqlite_basics.py
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional

class TaskDatabase:
    """任务数据库管理类"""
    
    def __init__(self, db_path: str = "tasks.db"):
        """初始化数据库连接"""
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """初始化数据库表结构"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # 创建任务表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT,
                    completed BOOLEAN DEFAULT FALSE,
                    priority INTEGER DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # 创建用户表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # 创建用户任务关联表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_tasks (
                    user_id INTEGER,
                    task_id INTEGER,
                    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users (id),
                    FOREIGN KEY (task_id) REFERENCES tasks (id),
                    PRIMARY KEY (user_id, task_id)
                )
            """)
            
            conn.commit()
            print("数据库初始化完成")
    
    def create_task(self, title: str, description: str = None, priority: int = 1) -> int:
        """创建新任务"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO tasks (title, description, priority)
                VALUES (?, ?, ?)
            """, (title, description, priority))
            
            task_id = cursor.lastrowid
            conn.commit()
            print(f"创建任务成功，ID: {task_id}")
            return task_id
    
    def get_task(self, task_id: int) -> Optional[Dict]:
        """根据ID获取任务"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row  # 使结果可以像字典一样访问
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
            row = cursor.fetchone()
            
            if row:
                return dict(row)
            return None
    
    def get_all_tasks(self) -> List[Dict]:
        """获取所有任务"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM tasks 
                ORDER BY created_at DESC
            """)
            
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def update_task(self, task_id: int, **kwargs) -> bool:
        """更新任务"""
        if not kwargs:
            return False
        
        # 构建动态更新语句
        set_clauses = []
        values = []
        
        for key, value in kwargs.items():
            if key in ['title', 'description', 'completed', 'priority']:
                set_clauses.append(f"{key} = ?")
                values.append(value)
        
        if not set_clauses:
            return False
        
        # 添加更新时间
        set_clauses.append("updated_at = ?")
        values.append(datetime.now().isoformat())
        values.append(task_id)
        
        sql = f"UPDATE tasks SET {', '.join(set_clauses)} WHERE id = ?"
        
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(sql, values)
            
            if cursor.rowcount > 0:
                conn.commit()
                print(f"更新任务 {task_id} 成功")
                return True
            else:
                print(f"任务 {task_id} 不存在")
                return False
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            
            if cursor.rowcount > 0:
                conn.commit()
                print(f"删除任务 {task_id} 成功")
                return True
            else:
                print(f"任务 {task_id} 不存在")
                return False
    
    def search_tasks(self, keyword: str) -> List[Dict]:
        """搜索任务"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM tasks 
                WHERE title LIKE ? OR description LIKE ?
                ORDER BY created_at DESC
            """, (f"%{keyword}%", f"%{keyword}%"))
            
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def get_tasks_by_status(self, completed: bool) -> List[Dict]:
        """根据完成状态获取任务"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT * FROM tasks 
                WHERE completed = ?
                ORDER BY priority DESC, created_at DESC
            """, (completed,))
            
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def get_task_statistics(self) -> Dict:
        """获取任务统计信息"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # 总任务数
            cursor.execute("SELECT COUNT(*) FROM tasks")
            total = cursor.fetchone()[0]
            
            # 已完成任务数
            cursor.execute("SELECT COUNT(*) FROM tasks WHERE completed = TRUE")
            completed = cursor.fetchone()[0]
            
            # 按优先级统计
            cursor.execute("""
                SELECT priority, COUNT(*) 
                FROM tasks 
                GROUP BY priority 
                ORDER BY priority
            """)
            priority_stats = dict(cursor.fetchall())
            
            return {
                "total": total,
                "completed": completed,
                "pending": total - completed,
                "completion_rate": (completed / total * 100) if total > 0 else 0,
                "priority_distribution": priority_stats
            }
    
    def create_user(self, name: str, email: str) -> int:
        """创建用户"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute("""
                    INSERT INTO users (name, email)
                    VALUES (?, ?)
                """, (name, email))
                
                user_id = cursor.lastrowid
                conn.commit()
                print(f"创建用户成功，ID: {user_id}")
                return user_id
            except sqlite3.IntegrityError:
                print(f"邮箱 {email} 已存在")
                return None
    
    def assign_task_to_user(self, user_id: int, task_id: int) -> bool:
        """将任务分配给用户"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            try:
                cursor.execute("""
                    INSERT INTO user_tasks (user_id, task_id)
                    VALUES (?, ?)
                """, (user_id, task_id))
                
                conn.commit()
                print(f"任务 {task_id} 分配给用户 {user_id} 成功")
                return True
            except sqlite3.IntegrityError:
                print("任务分配失败：用户或任务不存在，或已经分配")
                return False
    
    def get_user_tasks(self, user_id: int) -> List[Dict]:
        """获取用户的所有任务"""
        with sqlite3.connect(self.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT t.*, ut.assigned_at
                FROM tasks t
                JOIN user_tasks ut ON t.id = ut.task_id
                WHERE ut.user_id = ?
                ORDER BY t.priority DESC, t.created_at DESC
            """, (user_id,))
            
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def close(self):
        """关闭数据库连接（在这个实现中不需要，因为使用了上下文管理器）"""
        pass

def demonstrate_database_operations():
    """演示数据库操作"""
    print("=== SQLite数据库操作演示 ===\n")
    
    # 删除旧的数据库文件（如果存在）
    if os.path.exists("demo_tasks.db"):
        os.remove("demo_tasks.db")
    
    # 创建数据库实例
    db = TaskDatabase("demo_tasks.db")
    
    print("1. 创建任务")
    task1_id = db.create_task("学习Python", "掌握Python基础语法", 3)
    task2_id = db.create_task("学习SQL", "学习数据库查询语言", 4)
    task3_id = db.create_task("构建项目", "创建一个完整的Web应用", 5)
    print()
    
    print("2. 获取所有任务")
    all_tasks = db.get_all_tasks()
    for task in all_tasks:
        print(f"  [{task['id']}] {task['title']} - 优先级: {task['priority']}")
    print()
    
    print("3. 获取单个任务")
    task = db.get_task(task1_id)
    if task:
        print(f"  任务详情: {task['title']} - {task['description']}")
    print()
    
    print("4. 更新任务")
    db.update_task(task1_id, completed=True, description="已完成Python基础学习")
    updated_task = db.get_task(task1_id)
    print(f"  更新后: {updated_task['title']} - 完成状态: {updated_task['completed']}")
    print()
    
    print("5. 搜索任务")
    search_results = db.search_tasks("学习")
    print(f"  搜索'学习'的结果 ({len(search_results)}个):")
    for task in search_results:
        print(f"    [{task['id']}] {task['title']}")
    print()
    
    print("6. 按状态获取任务")
    completed_tasks = db.get_tasks_by_status(True)
    pending_tasks = db.get_tasks_by_status(False)
    print(f"  已完成任务: {len(completed_tasks)}个")
    print(f"  待完成任务: {len(pending_tasks)}个")
    print()
    
    print("7. 获取统计信息")
    stats = db.get_task_statistics()
    print(f"  总任务数: {stats['total']}")
    print(f"  完成率: {stats['completion_rate']:.1f}%")
    print(f"  优先级分布: {stats['priority_distribution']}")
    print()
    
    print("8. 用户和任务关联")
    user1_id = db.create_user("张三", "zhangsan@example.com")
    user2_id = db.create_user("李四", "lisi@example.com")
    
    if user1_id and user2_id:
        db.assign_task_to_user(user1_id, task1_id)
        db.assign_task_to_user(user1_id, task2_id)
        db.assign_task_to_user(user2_id, task3_id)
        
        print(f"  用户 {user1_id} 的任务:")
        user_tasks = db.get_user_tasks(user1_id)
        for task in user_tasks:
            print(f"    [{task['id']}] {task['title']}")
    print()
    
    print("9. 删除任务")
    db.delete_task(task3_id)
    remaining_tasks = db.get_all_tasks()
    print(f"  剩余任务数: {len(remaining_tasks)}")
    print()
    
    print("演示完成！")
    
    # 清理演示数据库
    if os.path.exists("demo_tasks.db"):
        os.remove("demo_tasks.db")
        print("清理演示数据库文件")

if __name__ == "__main__":
    demonstrate_database_operations()