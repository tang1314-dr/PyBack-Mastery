"""
RESTful任务管理API - 完整解决方案

这是练习项目的参考实现，展示了如何使用FastAPI构建完整的RESTful API。
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

# 创建FastAPI应用实例
app = FastAPI(
    title="任务管理API",
    description="一个完整的RESTful任务管理API",
    version="1.0.0"
)

# 定义Pydantic数据模型
class Task(BaseModel):
    """完整的任务模型"""
    id: int
    title: str = Field(..., min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")
    completed: bool = Field(False, description="完成状态")
    priority: int = Field(1, ge=1, le=5, description="优先级（1-5）")
    created_at: str = Field(..., description="创建时间")

class TaskCreate(BaseModel):
    """创建任务时的输入模型"""
    title: str = Field(..., min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")
    completed: bool = Field(False, description="完成状态")
    priority: int = Field(1, ge=1, le=5, description="优先级（1-5）")

class TaskUpdate(BaseModel):
    """更新任务时的输入模型"""
    title: Optional[str] = Field(None, min_length=1, max_length=100, description="任务标题")
    description: Optional[str] = Field(None, max_length=500, description="任务描述")
    completed: Optional[bool] = Field(None, description="完成状态")
    priority: Optional[int] = Field(None, ge=1, le=5, description="优先级（1-5）")

# 内存存储
tasks_db = {}
task_counter = 0

# 辅助函数
def find_task(task_id: int) -> Optional[dict]:
    """查找任务"""
    return tasks_db.get(task_id)

def create_task_dict(task_id: int, task_data: TaskCreate) -> dict:
    """创建任务字典"""
    return {
        "id": task_id,
        "title": task_data.title,
        "description": task_data.description,
        "completed": task_data.completed,
        "priority": task_data.priority,
        "created_at": datetime.now().isoformat()
    }

# API端点实现

@app.get("/", tags=["根路径"])
async def root():
    """API根路径"""
    return {
        "message": "欢迎使用任务管理API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/tasks", response_model=List[Task], tags=["任务管理"])
async def get_tasks():
    """获取所有任务"""
    return list(tasks_db.values())

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED, tags=["任务管理"])
async def create_task(task_data: TaskCreate):
    """创建新任务"""
    global task_counter
    task_counter += 1
    
    new_task = create_task_dict(task_counter, task_data)
    tasks_db[task_counter] = new_task
    
    return new_task

@app.get("/tasks/{task_id}", response_model=Task, tags=["任务管理"])
async def get_task(task_id: int):
    """获取指定ID的任务"""
    task = find_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    return task

@app.put("/tasks/{task_id}", response_model=Task, tags=["任务管理"])
async def update_task(task_id: int, task_update: TaskUpdate):
    """更新指定ID的任务"""
    task = find_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    # 只更新提供的字段
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        task[field] = value
    
    # 更新修改时间
    task["updated_at"] = datetime.now().isoformat()
    
    return task

@app.delete("/tasks/{task_id}", tags=["任务管理"])
async def delete_task(task_id: int):
    """删除指定ID的任务"""
    task = find_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    deleted_task = tasks_db.pop(task_id)
    return {
        "message": f"任务ID {task_id} 删除成功",
        "deleted_task": deleted_task
    }

# 额外功能端点

@app.get("/tasks/stats", tags=["统计"])
async def get_tasks_stats():
    """获取任务统计信息"""
    total = len(tasks_db)
    completed = sum(1 for task in tasks_db.values() if task["completed"])
    pending = total - completed
    
    if total > 0:
        completion_rate = (completed / total) * 100
    else:
        completion_rate = 0
    
    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "completion_rate": round(completion_rate, 2)
    }

@app.get("/tasks/search", response_model=List[Task], tags=["搜索"])
async def search_tasks(
    q: Optional[str] = None,
    completed: Optional[bool] = None,
    priority: Optional[int] = None
):
    """搜索和筛选任务"""
    results = list(tasks_db.values())
    
    # 按关键词搜索
    if q:
        q_lower = q.lower()
        results = [
            task for task in results
            if q_lower in task["title"].lower() 
            or (task["description"] and q_lower in task["description"].lower())
        ]
    
    # 按完成状态筛选
    if completed is not None:
        results = [task for task in results if task["completed"] == completed]
    
    # 按优先级筛选
    if priority is not None:
        results = [task for task in results if task["priority"] == priority]
    
    return results

@app.patch("/tasks/{task_id}/toggle", response_model=Task, tags=["任务管理"])
async def toggle_task_completion(task_id: int):
    """切换任务完成状态"""
    task = find_task(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    task["completed"] = not task["completed"]
    task["updated_at"] = datetime.now().isoformat()
    
    return task

@app.delete("/tasks", tags=["批量操作"])
async def delete_all_tasks():
    """删除所有任务"""
    deleted_count = len(tasks_db)
    tasks_db.clear()
    global task_counter
    task_counter = 0
    
    return {
        "message": f"成功删除 {deleted_count} 个任务",
        "deleted_count": deleted_count
    }

# 健康检查端点
@app.get("/health", tags=["系统"])
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "tasks_count": len(tasks_db)
    }

if __name__ == "__main__":
    import uvicorn
    print("启动任务管理API服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    uvicorn.run(app, host="0.0.0.0", port=8000)