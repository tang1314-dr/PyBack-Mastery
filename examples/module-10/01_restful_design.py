"""
RESTful API设计示例
演示如何设计符合RESTful规范的API资源和端点

RESTful设计原则：
1. 使用HTTP方法表示操作（GET、POST、PUT、DELETE）
2. 使用名词表示资源，避免动词
3. 使用HTTP状态码表示结果
4. 保持无状态
5. 统一的接口设计

安装依赖：
pip install fastapi uvicorn

运行方式：
uvicorn 01_restful_design:app --reload
"""

from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum

app = FastAPI(
    title="RESTful API设计示例",
    description="展示RESTful API设计的最佳实践",
    version="1.0.0"
)

# 枚举类型
class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

# 数据模型
class User(BaseModel):
    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    is_active: bool = True
    created_at: datetime

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    full_name: Optional[str] = Field(None, max_length=100)
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[str] = Field(None, regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    full_name: Optional[str] = Field(None, max_length=100)
    is_active: Optional[bool] = None

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: TaskStatus
    priority: TaskPriority
    assignee_id: Optional[int] = None
    created_at: datetime
    updated_at: datetime
    due_date: Optional[datetime] = None

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    priority: TaskPriority = TaskPriority.MEDIUM
    assignee_id: Optional[int] = None
    due_date: Optional[datetime] = None

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[TaskStatus] = None
    priority: Optional[TaskPriority] = None
    assignee_id: Optional[int] = None
    due_date: Optional[datetime] = None

class Project(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    owner_id: int
    is_active: bool = True
    created_at: datetime

class ProjectCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    owner_id: int

# 内存存储（实际项目中使用数据库）
users_db = {}
tasks_db = {}
projects_db = {}
user_counter = 0
task_counter = 0
project_counter = 0

# ===== 用户资源 API =====

@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED, tags=["用户管理"])
async def create_user(user_data: UserCreate):
    """
    创建新用户
    
    RESTful设计要点：
    - 使用POST方法创建资源
    - 返回201状态码表示创建成功
    - 返回创建的资源数据
    """
    global user_counter
    user_counter += 1
    
    # 检查用户名和邮箱是否已存在
    for user in users_db.values():
        if user["username"] == user_data.username:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="用户名已存在"
            )
        if user["email"] == user_data.email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="邮箱已存在"
            )
    
    new_user = {
        "id": user_counter,
        "username": user_data.username,
        "email": user_data.email,
        "full_name": user_data.full_name,
        "is_active": True,
        "created_at": datetime.now()
    }
    
    users_db[user_counter] = new_user
    return new_user

@app.get("/users", response_model=List[User], tags=["用户管理"])
async def get_users(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="返回的记录数"),
    is_active: Optional[bool] = Query(None, description="按激活状态筛选")
):
    """
    获取用户列表
    
    RESTful设计要点：
    - 使用GET方法获取资源集合
    - 支持分页参数
    - 支持筛选参数
    """
    users = list(users_db.values())
    
    # 筛选
    if is_active is not None:
        users = [user for user in users if user["is_active"] == is_active]
    
    # 分页
    total = len(users)
    users = users[skip:skip + limit]
    
    return users

@app.get("/users/{user_id}", response_model=User, tags=["用户管理"])
async def get_user(user_id: int):
    """
    根据ID获取用户
    
    RESTful设计要点：
    - 使用GET方法获取单个资源
    - 资源不存在时返回404状态码
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户ID {user_id} 不存在"
        )
    
    return users_db[user_id]

@app.put("/users/{user_id}", response_model=User, tags=["用户管理"])
async def update_user(user_id: int, user_data: UserUpdate):
    """
    更新用户信息
    
    RESTful设计要点：
    - 使用PUT方法更新整个资源
    - 支持部分更新（只更新提供的字段）
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户ID {user_id} 不存在"
        )
    
    user = users_db[user_id]
    update_data = user_data.dict(exclude_unset=True)
    
    # 检查用户名和邮箱唯一性
    for uid, existing_user in users_db.items():
        if uid != user_id:
            if "username" in update_data and existing_user["username"] == update_data["username"]:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="用户名已存在"
                )
            if "email" in update_data and existing_user["email"] == update_data["email"]:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="邮箱已存在"
                )
    
    # 更新字段
    for field, value in update_data.items():
        user[field] = value
    
    return user

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["用户管理"])
async def delete_user(user_id: int):
    """
    删除用户
    
    RESTful设计要点：
    - 使用DELETE方法删除资源
    - 返回204状态码表示删除成功且无内容返回
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户ID {user_id} 不存在"
        )
    
    del users_db[user_id]
    # 204状态码不返回内容

# ===== 任务资源 API =====

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["任务管理"])
async def create_task(task_data: TaskCreate):
    """创建新任务"""
    global task_counter
    task_counter += 1
    
    # 验证分配者是否存在
    if task_data.assignee_id and task_data.assignee_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"分配者ID {task_data.assignee_id} 不存在"
        )
    
    new_task = {
        "id": task_counter,
        "title": task_data.title,
        "description": task_data.description,
        "status": TaskStatus.PENDING,
        "priority": task_data.priority,
        "assignee_id": task_data.assignee_id,
        "created_at": datetime.now(),
        "updated_at": datetime.now(),
        "due_date": task_data.due_date
    }
    
    tasks_db[task_counter] = new_task
    return new_task

@app.get("/tasks", response_model=List[Task], tags=["任务管理"])
async def get_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[TaskStatus] = Query(None, description="按状态筛选"),
    priority: Optional[TaskPriority] = Query(None, description="按优先级筛选"),
    assignee_id: Optional[int] = Query(None, description="按分配者筛选")
):
    """获取任务列表"""
    tasks = list(tasks_db.values())
    
    # 筛选
    if status:
        tasks = [task for task in tasks if task["status"] == status]
    if priority:
        tasks = [task for task in tasks if task["priority"] == priority]
    if assignee_id:
        tasks = [task for task in tasks if task["assignee_id"] == assignee_id]
    
    # 排序（按优先级和创建时间）
    priority_order = {"urgent": 4, "high": 3, "medium": 2, "low": 1}
    tasks.sort(key=lambda x: (priority_order.get(x["priority"], 0), x["created_at"]), reverse=True)
    
    # 分页
    total = len(tasks)
    tasks = tasks[skip:skip + limit]
    
    return tasks

@app.get("/tasks/{task_id}", response_model=Task, tags=["任务管理"])
async def get_task(task_id: int):
    """获取单个任务"""
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    return tasks_db[task_id]

@app.put("/tasks/{task_id}", response_model=Task, tags=["任务管理"])
async def update_task(task_id: int, task_data: TaskUpdate):
    """更新任务"""
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    task = tasks_db[task_id]
    update_data = task_data.dict(exclude_unset=True)
    
    # 验证分配者是否存在
    if "assignee_id" in update_data and update_data["assignee_id"] and update_data["assignee_id"] not in users_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"分配者ID {update_data['assignee_id']} 不存在"
        )
    
    # 更新字段
    for field, value in update_data.items():
        task[field] = value
    
    task["updated_at"] = datetime.now()
    
    return task

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["任务管理"])
async def delete_task(task_id: int):
    """删除任务"""
    if task_id not in tasks_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    del tasks_db[task_id]

# ===== 嵌套资源 API =====

@app.get("/users/{user_id}/tasks", response_model=List[Task], tags=["用户任务"])
async def get_user_tasks(user_id: int):
    """
    获取用户的任务
    
    RESTful设计要点：
    - 嵌套资源表示从属关系
    - URL结构：/users/{user_id}/tasks
    """
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户ID {user_id} 不存在"
        )
    
    user_tasks = [task for task in tasks_db.values() if task["assignee_id"] == user_id]
    return user_tasks

@app.post("/users/{user_id}/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["用户任务"])
async def create_user_task(user_id: int, task_data: TaskCreate):
    """为用户创建任务"""
    if user_id not in users_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"用户ID {user_id} 不存在"
        )
    
    # 自动设置分配者
    task_data.assignee_id = user_id
    return await create_task(task_data)

# ===== 批量操作 API =====

@app.patch("/tasks/bulk-update", tags=["批量操作"])
async def bulk_update_tasks(
    task_ids: List[int],
    status: Optional[TaskStatus] = None,
    priority: Optional[TaskPriority] = None
):
    """
    批量更新任务
    
    RESTful设计要点：
    - 使用PATCH方法进行部分更新
    - 支持批量操作
    """
    updated_tasks = []
    
    for task_id in task_ids:
        if task_id in tasks_db:
            task = tasks_db[task_id]
            if status:
                task["status"] = status
            if priority:
                task["priority"] = priority
            task["updated_at"] = datetime.now()
            updated_tasks.append(task)
    
    return {
        "message": f"成功更新 {len(updated_tasks)} 个任务",
        "updated_tasks": updated_tasks
    }

# ===== 统计和聚合 API =====

@app.get("/stats/tasks", tags=["统计"])
async def get_task_statistics():
    """
    获取任务统计信息
    
    RESTful设计要点：
    - 统计信息作为独立资源
    - 使用清晰的URL路径
    """
    total_tasks = len(tasks_db)
    
    status_counts = {}
    priority_counts = {}
    
    for task in tasks_db.values():
        # 统计状态
        status = task["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
        
        # 统计优先级
        priority = task["priority"]
        priority_counts[priority] = priority_counts.get(priority, 0) + 1
    
    return {
        "total_tasks": total_tasks,
        "status_distribution": status_counts,
        "priority_distribution": priority_counts,
        "completion_rate": (status_counts.get("completed", 0) / total_tasks * 100) if total_tasks > 0 else 0
    }

@app.get("/stats/users", tags=["统计"])
async def get_user_statistics():
    """获取用户统计信息"""
    total_users = len(users_db)
    active_users = sum(1 for user in users_db.values() if user["is_active"])
    
    # 用户任务分布
    user_task_counts = {}
    for task in tasks_db.values():
        if task["assignee_id"]:
            user_id = task["assignee_id"]
            user_task_counts[user_id] = user_task_counts.get(user_id, 0) + 1
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "inactive_users": total_users - active_users,
        "users_with_tasks": len(user_task_counts),
        "average_tasks_per_user": sum(user_task_counts.values()) / len(user_task_counts) if user_task_counts else 0
    }

# ===== API版本控制示例 =====

@app.get("/v1/tasks", tags=["版本控制"])
async def get_tasks_v1():
    """API版本1 - 简化的任务列表"""
    tasks = []
    for task in tasks_db.values():
        tasks.append({
            "id": task["id"],
            "title": task["title"],
            "status": task["status"]
        })
    return tasks

@app.get("/v2/tasks", tags=["版本控制"])
async def get_tasks_v2():
    """API版本2 - 完整的任务列表"""
    return list(tasks_db.values())

# ===== 健康检查和元数据 =====

@app.get("/health", tags=["系统"])
async def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0",
        "data": {
            "users_count": len(users_db),
            "tasks_count": len(tasks_db)
        }
    }

@app.get("/", tags=["系统"])
async def api_info():
    """API信息"""
    return {
        "name": "RESTful API设计示例",
        "version": "1.0.0",
        "description": "展示RESTful API设计的最佳实践",
        "endpoints": {
            "users": "/users",
            "tasks": "/tasks",
            "statistics": "/stats",
            "documentation": "/docs"
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("启动RESTful API设计示例服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    uvicorn.run(app, host="0.0.0.0", port=8000)