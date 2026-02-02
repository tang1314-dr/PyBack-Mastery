"""
FastAPI基础路由示例
演示如何创建FastAPI应用并定义基本的GET、POST、PUT、DELETE路由

安装依赖：
pip install fastapi uvicorn

运行方式：
uvicorn 01_basic_routes:app --reload

访问文档：
http://localhost:8000/docs
"""

from fastapi import FastAPI
from typing import Dict, List

# 创建FastAPI应用实例
app = FastAPI(
    title="任务管理API",
    description="一个简单的任务管理API示例",
    version="1.0.0"
)

# 内存存储（实际项目中应使用数据库）
tasks = [
    {"id": 1, "title": "学习Python", "completed": False},
    {"id": 2, "title": "学习FastAPI", "completed": False},
    {"id": 3, "title": "构建API", "completed": True}
]

# GET路由 - 获取所有任务
@app.get("/")
async def root():
    """根路径，返回欢迎信息"""
    return {"message": "欢迎使用任务管理API"}

@app.get("/tasks")
async def get_tasks() -> List[Dict]:
    """获取所有任务"""
    return tasks

@app.get("/tasks/{task_id}")
async def get_task(task_id: int) -> Dict:
    """根据ID获取单个任务"""
    for task in tasks:
        if task["id"] == task_id:
            return task
    return {"error": "任务未找到"}

# POST路由 - 创建新任务
@app.post("/tasks")
async def create_task(task_data: Dict) -> Dict:
    """创建新任务"""
    new_id = max([task["id"] for task in tasks]) + 1 if tasks else 1
    new_task = {
        "id": new_id,
        "title": task_data.get("title", ""),
        "completed": task_data.get("completed", False)
    }
    tasks.append(new_task)
    return {"message": "任务创建成功", "task": new_task}

# PUT路由 - 更新任务
@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task_data: Dict) -> Dict:
    """更新指定ID的任务"""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks[i].update(task_data)
            return {"message": "任务更新成功", "task": tasks[i]}
    return {"error": "任务未找到"}

# DELETE路由 - 删除任务
@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int) -> Dict:
    """删除指定ID的任务"""
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            deleted_task = tasks.pop(i)
            return {"message": "任务删除成功", "task": deleted_task}
    return {"error": "任务未找到"}

# 健康检查端点
@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "tasks_count": len(tasks)}

if __name__ == "__main__":
    import uvicorn
    print("启动FastAPI服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    uvicorn.run(app, host="0.0.0.0", port=8000)