"""
RESTful任务管理API - 练习项目脚手架

任务要求：
1. 实现GET /tasks获取所有任务
2. 实现POST /tasks创建新任务
3. 实现GET /tasks/{id}获取单个任务
4. 实现PUT /tasks/{id}更新任务
5. 实现DELETE /tasks/{id}删除任务
6. 使用Pydantic模型进行数据验证
7. 返回适当的HTTP状态码

安装依赖：
pip install fastapi uvicorn pydantic

运行方式：
uvicorn main:app --reload

测试API：
访问 http://localhost:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

# TODO: 创建FastAPI应用实例
app = None

# TODO: 定义Task数据模型
class Task(BaseModel):
    # 在这里定义任务的字段
    pass

class TaskCreate(BaseModel):
    # 在这里定义创建任务时需要的字段
    pass

class TaskUpdate(BaseModel):
    # 在这里定义更新任务时需要的字段
    pass

# TODO: 创建内存存储
tasks = []
task_counter = 0

# TODO: 实现GET /tasks - 获取所有任务
@app.get("/tasks")
async def get_tasks():
    """获取所有任务"""
    # 在这里实现获取所有任务的逻辑
    pass

# TODO: 实现POST /tasks - 创建新任务
@app.post("/tasks")
async def create_task():
    """创建新任务"""
    # 在这里实现创建任务的逻辑
    pass

# TODO: 实现GET /tasks/{task_id} - 获取单个任务
@app.get("/tasks/{task_id}")
async def get_task():
    """获取单个任务"""
    # 在这里实现获取单个任务的逻辑
    pass

# TODO: 实现PUT /tasks/{task_id} - 更新任务
@app.put("/tasks/{task_id}")
async def update_task():
    """更新任务"""
    # 在这里实现更新任务的逻辑
    pass

# TODO: 实现DELETE /tasks/{task_id} - 删除任务
@app.delete("/tasks/{task_id}")
async def delete_task():
    """删除任务"""
    # 在这里实现删除任务的逻辑
    pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)