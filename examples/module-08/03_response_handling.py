"""
FastAPI响应处理示例
演示如何返回不同格式的响应、设置状态码和处理错误

安装依赖：
pip install fastapi uvicorn

运行方式：
uvicorn 03_response_handling:app --reload
"""

from fastapi import FastAPI, HTTPException, status, Response
from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse, FileResponse
from pydantic import BaseModel
from typing import Dict, List, Optional
from datetime import datetime
import json

app = FastAPI(title="响应处理示例", version="1.0.0")

# 数据模型
class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: str

class ErrorResponse(BaseModel):
    error: str
    message: str
    timestamp: str
    status_code: int

class SuccessResponse(BaseModel):
    success: bool
    data: Dict
    message: str
    timestamp: str

# 内存存储
tasks = [
    {"id": 1, "title": "学习FastAPI", "description": "掌握FastAPI基础", "completed": False, "created_at": "2024-01-01T10:00:00"},
    {"id": 2, "title": "构建API", "description": "创建RESTful API", "completed": True, "created_at": "2024-01-02T11:00:00"}
]

# 1. 基本JSON响应
@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    """返回标准JSON响应"""
    return tasks

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """返回单个任务，演示404错误处理"""
    task = next((task for task in tasks if task["id"] == task_id), None)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    return task

# 2. 自定义状态码响应
@app.post("/tasks", status_code=status.HTTP_201_CREATED)
async def create_task(task_data: Dict):
    """创建任务，返回201状态码"""
    new_id = max([task["id"] for task in tasks]) + 1 if tasks else 1
    new_task = {
        "id": new_id,
        "title": task_data.get("title", ""),
        "description": task_data.get("description"),
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    tasks.append(new_task)
    
    return {
        "message": "任务创建成功",
        "task": new_task,
        "status": "created"
    }

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: int):
    """删除任务，返回204状态码（无内容）"""
    task_index = next((i for i, task in enumerate(tasks) if task["id"] == task_id), None)
    if task_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"任务ID {task_id} 不存在"
        )
    
    tasks.pop(task_index)
    # 204状态码不应该返回内容
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# 3. 自定义JSONResponse
@app.get("/tasks/{task_id}/details")
async def get_task_details(task_id: int):
    """返回自定义JSON响应格式"""
    task = next((task for task in tasks if task["id"] == task_id), None)
    
    if not task:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={
                "success": False,
                "error": "NOT_FOUND",
                "message": f"任务ID {task_id} 不存在",
                "timestamp": datetime.now().isoformat(),
                "status_code": 404
            }
        )
    
    return JSONResponse(
        status_code=status.HTTP_200_OK,
        content={
            "success": True,
            "data": task,
            "message": "获取任务详情成功",
            "timestamp": datetime.now().isoformat()
        }
    )

# 4. 不同格式的响应
@app.get("/tasks/export/json")
async def export_tasks_json():
    """导出任务为JSON格式"""
    export_data = {
        "export_time": datetime.now().isoformat(),
        "total_tasks": len(tasks),
        "tasks": tasks
    }
    
    return JSONResponse(
        content=export_data,
        headers={"Content-Disposition": "attachment; filename=tasks.json"}
    )

@app.get("/tasks/export/text", response_class=PlainTextResponse)
async def export_tasks_text():
    """导出任务为纯文本格式"""
    text_content = "任务列表\n" + "="*20 + "\n\n"
    
    for task in tasks:
        status = "✓" if task["completed"] else "○"
        text_content += f"{status} [{task['id']}] {task['title']}\n"
        if task.get("description"):
            text_content += f"    描述: {task['description']}\n"
        text_content += f"    创建时间: {task['created_at']}\n\n"
    
    return PlainTextResponse(
        content=text_content,
        headers={"Content-Disposition": "attachment; filename=tasks.txt"}
    )

@app.get("/tasks/report", response_class=HTMLResponse)
async def get_tasks_report():
    """生成任务报告HTML页面"""
    completed_count = sum(1 for task in tasks if task["completed"])
    pending_count = len(tasks) - completed_count
    
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>任务报告</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{ color: #333; border-bottom: 2px solid #ddd; padding-bottom: 10px; }}
            .stats {{ background: #f5f5f5; padding: 20px; margin: 20px 0; border-radius: 5px; }}
            .task {{ margin: 10px 0; padding: 10px; border-left: 4px solid #007bff; }}
            .completed {{ border-left-color: #28a745; }}
            .pending {{ border-left-color: #ffc107; }}
        </style>
    </head>
    <body>
        <h1 class="header">任务管理报告</h1>
        
        <div class="stats">
            <h2>统计信息</h2>
            <p><strong>总任务数:</strong> {len(tasks)}</p>
            <p><strong>已完成:</strong> {completed_count}</p>
            <p><strong>待完成:</strong> {pending_count}</p>
            <p><strong>完成率:</strong> {(completed_count/len(tasks)*100):.1f}%</p>
            <p><strong>生成时间:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        
        <h2>任务列表</h2>
    """
    
    for task in tasks:
        status_class = "completed" if task["completed"] else "pending"
        status_text = "已完成" if task["completed"] else "待完成"
        
        html_content += f"""
        <div class="task {status_class}">
            <h3>[{task['id']}] {task['title']} - {status_text}</h3>
            <p><strong>描述:</strong> {task.get('description', '无')}</p>
            <p><strong>创建时间:</strong> {task['created_at']}</p>
        </div>
        """
    
    html_content += """
    </body>
    </html>
    """
    
    return HTMLResponse(content=html_content)

# 5. 错误处理和自定义异常
class TaskNotFoundError(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id
        self.message = f"任务ID {task_id} 不存在"

class TaskValidationError(Exception):
    def __init__(self, message: str):
        self.message = message

@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(request, exc: TaskNotFoundError):
    """自定义异常处理器"""
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "error": "TASK_NOT_FOUND",
            "message": exc.message,
            "task_id": exc.task_id,
            "timestamp": datetime.now().isoformat(),
            "status_code": 404
        }
    )

@app.exception_handler(TaskValidationError)
async def task_validation_handler(request, exc: TaskValidationError):
    """任务验证错误处理器"""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "VALIDATION_ERROR",
            "message": exc.message,
            "timestamp": datetime.now().isoformat(),
            "status_code": 400
        }
    )

@app.put("/tasks/{task_id}/validate")
async def update_task_with_validation(task_id: int, task_data: Dict):
    """演示自定义异常的使用"""
    task = next((task for task in tasks if task["id"] == task_id), None)
    if not task:
        raise TaskNotFoundError(task_id)
    
    # 验证数据
    if "title" in task_data and len(task_data["title"].strip()) == 0:
        raise TaskValidationError("任务标题不能为空")
    
    if "title" in task_data and len(task_data["title"]) > 100:
        raise TaskValidationError("任务标题不能超过100个字符")
    
    # 更新任务
    for key, value in task_data.items():
        if key in task:
            task[key] = value
    
    return {
        "success": True,
        "message": "任务更新成功",
        "task": task,
        "timestamp": datetime.now().isoformat()
    }

# 6. 响应头设置
@app.get("/tasks/cached")
async def get_cached_tasks(response: Response):
    """设置缓存响应头"""
    response.headers["Cache-Control"] = "public, max-age=300"  # 缓存5分钟
    response.headers["X-Custom-Header"] = "TaskAPI-v1.0"
    response.headers["X-Total-Tasks"] = str(len(tasks))
    
    return {
        "tasks": tasks,
        "cache_info": "此响应将被缓存5分钟",
        "timestamp": datetime.now().isoformat()
    }

# 7. 条件响应
@app.get("/tasks/summary")
async def get_tasks_summary(include_details: bool = False):
    """根据参数返回不同详细程度的响应"""
    if include_details:
        return {
            "summary": {
                "total": len(tasks),
                "completed": sum(1 for task in tasks if task["completed"]),
                "pending": sum(1 for task in tasks if not task["completed"])
            },
            "tasks": tasks,
            "generated_at": datetime.now().isoformat()
        }
    else:
        return {
            "summary": {
                "total": len(tasks),
                "completed": sum(1 for task in tasks if task["completed"]),
                "pending": sum(1 for task in tasks if not task["completed"])
            },
            "message": "使用 ?include_details=true 获取详细信息"
        }

# 8. 流式响应（模拟）
@app.get("/tasks/stream")
async def stream_tasks():
    """模拟流式响应"""
    import asyncio
    
    async def generate_tasks():
        yield '{"tasks": ['
        for i, task in enumerate(tasks):
            if i > 0:
                yield ','
            yield json.dumps(task, ensure_ascii=False)
            await asyncio.sleep(0.1)  # 模拟延迟
        yield ']}'
    
    from fastapi.responses import StreamingResponse
    return StreamingResponse(
        generate_tasks(),
        media_type="application/json",
        headers={"X-Stream-Type": "tasks"}
    )

if __name__ == "__main__":
    import uvicorn
    print("启动响应处理示例服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    uvicorn.run(app, host="0.0.0.0", port=8000)