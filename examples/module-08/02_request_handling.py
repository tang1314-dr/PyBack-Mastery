"""
FastAPI请求处理示例
演示如何处理路径参数、查询参数、请求体和请求头

安装依赖：
pip install fastapi uvicorn pydantic

运行方式：
uvicorn 02_request_handling:app --reload
"""

from fastapi import FastAPI, Query, Path, Header, Body
from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime

app = FastAPI(title="请求处理示例", version="1.0.0")

# Pydantic模型定义
class Task(BaseModel):
    title: str = Field(..., min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")
    priority: int = Field(1, ge=1, le=5, description="优先级（1-5）")
    completed: bool = Field(False, description="是否完成")
    due_date: Optional[str] = Field(None, description="截止日期")

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    priority: Optional[int] = Field(None, ge=1, le=5)
    completed: Optional[bool] = None
    due_date: Optional[str] = None

class User(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    age: Optional[int] = Field(None, ge=0, le=150)

# 内存存储
tasks_db = {}
users_db = {}
task_counter = 0
user_counter = 0

# 1. 路径参数处理
@app.get("/users/{user_id}")
async def get_user(
    user_id: int = Path(..., gt=0, description="用户ID，必须大于0")
):
    """通过路径参数获取用户信息"""
    if user_id in users_db:
        return users_db[user_id]
    return {"error": f"用户ID {user_id} 不存在"}

@app.get("/users/{user_id}/tasks/{task_id}")
async def get_user_task(
    user_id: int = Path(..., gt=0, description="用户ID"),
    task_id: int = Path(..., gt=0, description="任务ID")
):
    """通过多个路径参数获取用户的特定任务"""
    if user_id not in users_db:
        return {"error": f"用户ID {user_id} 不存在"}
    
    user_tasks = [task for task in tasks_db.values() if task.get("user_id") == user_id]
    task = next((task for task in user_tasks if task["id"] == task_id), None)
    
    if task:
        return task
    return {"error": f"用户 {user_id} 的任务 {task_id} 不存在"}

# 2. 查询参数处理
@app.get("/tasks")
async def get_tasks(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="返回的记录数"),
    priority: Optional[int] = Query(None, ge=1, le=5, description="按优先级筛选"),
    completed: Optional[bool] = Query(None, description="按完成状态筛选"),
    search: Optional[str] = Query(None, min_length=1, description="搜索关键词")
):
    """使用查询参数获取任务列表"""
    result = list(tasks_db.values())
    
    # 按优先级筛选
    if priority is not None:
        result = [task for task in result if task.get("priority") == priority]
    
    # 按完成状态筛选
    if completed is not None:
        result = [task for task in result if task.get("completed") == completed]
    
    # 搜索功能
    if search:
        result = [
            task for task in result 
            if search.lower() in task.get("title", "").lower() 
            or search.lower() in task.get("description", "").lower()
        ]
    
    # 分页
    total = len(result)
    result = result[skip:skip + limit]
    
    return {
        "tasks": result,
        "total": total,
        "skip": skip,
        "limit": limit
    }

# 3. 请求体处理
@app.post("/users")
async def create_user(user: User):
    """使用Pydantic模型处理请求体"""
    global user_counter
    user_counter += 1
    
    new_user = {
        "id": user_counter,
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "created_at": datetime.now().isoformat()
    }
    
    users_db[user_counter] = new_user
    return {"message": "用户创建成功", "user": new_user}

@app.post("/tasks")
async def create_task(task: Task):
    """创建新任务"""
    global task_counter
    task_counter += 1
    
    new_task = {
        "id": task_counter,
        "title": task.title,
        "description": task.description,
        "priority": task.priority,
        "completed": task.completed,
        "due_date": task.due_date,
        "created_at": datetime.now().isoformat()
    }
    
    tasks_db[task_counter] = new_task
    return {"message": "任务创建成功", "task": new_task}

@app.put("/tasks/{task_id}")
async def update_task(
    task_id: int = Path(..., gt=0),
    task_update: TaskUpdate = Body(...)
):
    """使用部分更新模型更新任务"""
    if task_id not in tasks_db:
        return {"error": f"任务ID {task_id} 不存在"}
    
    task = tasks_db[task_id]
    update_data = task_update.dict(exclude_unset=True)  # 只获取设置的字段
    
    for field, value in update_data.items():
        task[field] = value
    
    task["updated_at"] = datetime.now().isoformat()
    
    return {"message": "任务更新成功", "task": task}

# 4. 请求头处理
@app.get("/protected")
async def protected_endpoint(
    authorization: Optional[str] = Header(None, description="认证令牌"),
    user_agent: Optional[str] = Header(None, alias="User-Agent"),
    x_request_id: Optional[str] = Header(None, alias="X-Request-ID")
):
    """演示请求头的处理"""
    if not authorization:
        return {"error": "缺少认证令牌"}
    
    if not authorization.startswith("Bearer "):
        return {"error": "无效的认证令牌格式"}
    
    token = authorization.replace("Bearer ", "")
    
    return {
        "message": "访问成功",
        "token": token,
        "user_agent": user_agent,
        "request_id": x_request_id,
        "timestamp": datetime.now().isoformat()
    }

# 5. 复合参数处理
@app.post("/users/{user_id}/tasks")
async def create_user_task(
    user_id: int = Path(..., gt=0, description="用户ID"),
    task: Task = Body(...),
    x_source: Optional[str] = Header(None, alias="X-Source", description="请求来源")
):
    """结合路径参数、请求体和请求头创建用户任务"""
    if user_id not in users_db:
        return {"error": f"用户ID {user_id} 不存在"}
    
    global task_counter
    task_counter += 1
    
    new_task = {
        "id": task_counter,
        "user_id": user_id,
        "title": task.title,
        "description": task.description,
        "priority": task.priority,
        "completed": task.completed,
        "due_date": task.due_date,
        "source": x_source,
        "created_at": datetime.now().isoformat()
    }
    
    tasks_db[task_counter] = new_task
    
    return {
        "message": f"为用户 {user_id} 创建任务成功",
        "task": new_task,
        "user": users_db[user_id]
    }

# 6. 表单数据处理
from fastapi import Form

@app.post("/upload-task")
async def upload_task_form(
    title: str = Form(..., min_length=1, max_length=100),
    description: str = Form("", max_length=500),
    priority: int = Form(1, ge=1, le=5),
    completed: bool = Form(False)
):
    """处理表单数据"""
    global task_counter
    task_counter += 1
    
    new_task = {
        "id": task_counter,
        "title": title,
        "description": description,
        "priority": priority,
        "completed": completed,
        "created_at": datetime.now().isoformat()
    }
    
    tasks_db[task_counter] = new_task
    return {"message": "通过表单创建任务成功", "task": new_task}

# 获取所有数据的端点（用于测试）
@app.get("/debug/all-data")
async def get_all_data():
    """获取所有数据（调试用）"""
    return {
        "users": users_db,
        "tasks": tasks_db,
        "counters": {
            "user_counter": user_counter,
            "task_counter": task_counter
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("启动请求处理示例服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    uvicorn.run(app, host="0.0.0.0", port=8000)