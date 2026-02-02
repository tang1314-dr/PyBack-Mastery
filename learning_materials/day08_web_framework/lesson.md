# Day 8: Web框架（FastAPI）

## 学习目标

- 理解Web应用的基本架构
- 掌握FastAPI框架的核心概念
- 学会定义路由和处理HTTP请求
- 掌握请求参数、请求体和请求头的处理
- 学会返回JSON响应和设置状态码
- 理解异步编程在Web框架中的应用

## 1. Web应用基础概念

### 1.1 什么是Web API

Web API（Application Programming Interface）是一种允许不同软件应用程序之间进行通信的接口。它使用HTTP协议来传输数据，通常以JSON格式返回数据。

### 1.2 HTTP协议基础

HTTP（HyperText Transfer Protocol）是Web通信的基础协议：

- **HTTP方法**：
  - GET：获取资源
  - POST：创建资源
  - PUT：更新资源
  - DELETE：删除资源
  - PATCH：部分更新资源

- **HTTP状态码**：
  - 200 OK：请求成功
  - 201 Created：资源创建成功
  - 400 Bad Request：请求错误
  - 404 Not Found：资源不存在
  - 500 Internal Server Error：服务器错误

### 1.3 RESTful API设计原则

REST（Representational State Transfer）是一种API设计风格：

- 使用HTTP方法表示操作
- 使用URL表示资源
- 无状态通信
- 统一的接口

## 2. FastAPI简介

### 2.1 为什么选择FastAPI

FastAPI是一个现代、快速的Python Web框架：

- **高性能**：基于Starlette和Pydantic，性能媲美NodeJS和Go
- **易于使用**：简洁的语法，易于学习和使用
- **自动文档**：自动生成交互式API文档
- **类型安全**：基于Python类型提示，提供编辑器支持
- **异步支持**：原生支持异步编程

### 2.2 安装FastAPI

```bash
pip install fastapi uvicorn
```

- `fastapi`：Web框架本身
- `uvicorn`：ASGI服务器，用于运行FastAPI应用

## 3. 第一个FastAPI应用

### 3.1 创建基本应用

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}
```

### 3.2 运行应用

```bash
uvicorn main:app --reload
```

- `main`：Python文件名
- `app`：FastAPI实例名
- `--reload`：代码更改时自动重启

### 3.3 访问API文档

FastAPI自动生成交互式文档：
- Swagger UI：`http://localhost:8000/docs`
- ReDoc：`http://localhost:8000/redoc`

## 4. 路由和HTTP方法

### 4.1 定义路由

```python
@app.get("/items")
async def get_items():
    return {"items": []}

@app.post("/items")
async def create_item():
    return {"message": "Item created"}

@app.put("/items/{item_id}")
async def update_item(item_id: int):
    return {"item_id": item_id, "message": "Item updated"}

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    return {"item_id": item_id, "message": "Item deleted"}
```

### 4.2 路径参数

```python
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    return {"user_id": user_id}

@app.get("/users/{user_id}/items/{item_id}")
async def get_user_item(user_id: int, item_id: int):
    return {"user_id": user_id, "item_id": item_id}
```

## 5. 请求处理

### 5.1 查询参数

```python
@app.get("/items")
async def get_items(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
```

### 5.2 请求体处理

使用Pydantic模型定义请求体结构：

```python
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    description: str = None
    price: float
    tax: float = None

@app.post("/items")
async def create_item(item: Item):
    return item
```

### 5.3 请求头处理

```python
from fastapi import Header

@app.get("/items")
async def get_items(user_agent: str = Header(None)):
    return {"User-Agent": user_agent}
```

## 6. 响应处理

### 6.1 JSON响应

FastAPI默认返回JSON响应：

```python
@app.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"item_id": item_id, "name": "Item Name"}
```

### 6.2 设置状态码

```python
from fastapi import status

@app.post("/items", status_code=status.HTTP_201_CREATED)
async def create_item(item: Item):
    return item
```

### 6.3 错误处理

```python
from fastapi import HTTPException

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    if item_id not in items_db:
        raise HTTPException(
            status_code=404, 
            detail="Item not found"
        )
    return items_db[item_id]
```

## 7. 数据验证

### 7.1 Pydantic模型

Pydantic提供强大的数据验证功能：

```python
from pydantic import BaseModel, Field
from typing import Optional

class Item(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: float = Field(..., gt=0)
    tax: Optional[float] = Field(None, ge=0)
```

### 7.2 查询参数验证

```python
from fastapi import Query

@app.get("/items")
async def get_items(
    q: Optional[str] = Query(None, min_length=3, max_length=50),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    return {"q": q, "skip": skip, "limit": limit}
```

## 8. 实践示例：任务管理API

让我们创建一个完整的任务管理API：

```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="任务管理API", version="1.0.0")

class Task(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: str

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)

# 内存存储
tasks = []
task_counter = 0

@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    return tasks

@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
async def create_task(task_data: TaskCreate):
    global task_counter
    task_counter += 1
    
    new_task = {
        "id": task_counter,
        "title": task_data.title,
        "description": task_data.description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }
    
    tasks.append(new_task)
    return new_task

@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    task = next((task for task in tasks if task["id"] == task_id), None)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task {task_id} not found"
        )
    return task
```

## 9. 异步编程

### 9.1 为什么使用异步

异步编程允许在等待I/O操作时处理其他请求，提高并发性能。

### 9.2 async/await语法

```python
import asyncio

@app.get("/slow-operation")
async def slow_operation():
    # 模拟异步操作
    await asyncio.sleep(1)
    return {"message": "Operation completed"}
```

## 10. 最佳实践

### 10.1 项目结构

```
project/
├── main.py          # 应用入口
├── models.py        # Pydantic模型
├── routers/         # 路由模块
│   ├── __init__.py
│   ├── tasks.py
│   └── users.py
├── database.py      # 数据库配置
└── requirements.txt # 依赖列表
```

### 10.2 错误处理

```python
from fastapi import Request
from fastapi.responses import JSONResponse

@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"message": f"ValueError: {exc}"}
    )
```

### 10.3 中间件

```python
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response
```

## 11. 总结

本节课我们学习了：

1. **Web API基础概念**：HTTP协议、RESTful设计原则
2. **FastAPI框架**：安装、基本使用、自动文档生成
3. **路由定义**：不同HTTP方法的使用
4. **请求处理**：路径参数、查询参数、请求体、请求头
5. **响应处理**：JSON响应、状态码、错误处理
6. **数据验证**：Pydantic模型的使用
7. **异步编程**：async/await语法
8. **最佳实践**：项目结构、错误处理、中间件

## 12. 练习作业

完成`examples/module-08/projects/task_api`目录下的练习项目：

1. 实现完整的任务管理API
2. 使用Pydantic进行数据验证
3. 实现适当的错误处理
4. 测试所有API端点

## 13. 扩展学习

- 学习FastAPI的依赖注入系统
- 了解FastAPI的安全功能
- 学习如何集成数据库
- 探索FastAPI的测试功能
- 学习如何部署FastAPI应用

## 14. 参考资源

- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [Pydantic文档](https://pydantic-docs.helpmanual.io/)
- [HTTP状态码参考](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)
- [RESTful API设计指南](https://restfulapi.net/)