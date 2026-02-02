# RESTful任务管理API - 练习项目

## 项目描述

创建一个完整的RESTful API，实现任务的增删改查功能，使用内存存储数据。

## 学习目标

- 掌握FastAPI框架的基本使用
- 理解RESTful API设计原则
- 学会使用Pydantic进行数据验证
- 掌握HTTP状态码的正确使用
- 学会处理API错误和异常

## 功能要求

### 1. 数据模型设计

定义以下Pydantic模型：

- `Task`: 完整的任务模型
  - `id`: 任务ID（整数）
  - `title`: 任务标题（字符串，必填，1-100字符）
  - `description`: 任务描述（字符串，可选，最多500字符）
  - `completed`: 完成状态（布尔值，默认False）
  - `priority`: 优先级（整数，1-5，默认1）
  - `created_at`: 创建时间（字符串）

- `TaskCreate`: 创建任务时的输入模型
  - 包含除id和created_at外的所有字段

- `TaskUpdate`: 更新任务时的输入模型
  - 所有字段都是可选的

### 2. API端点实现

#### GET /tasks
- 功能：获取所有任务
- 响应：任务列表
- 状态码：200 OK

#### POST /tasks
- 功能：创建新任务
- 请求体：TaskCreate模型
- 响应：创建的任务信息
- 状态码：201 Created

#### GET /tasks/{task_id}
- 功能：获取指定ID的任务
- 路径参数：task_id（整数）
- 响应：任务信息
- 状态码：200 OK（成功）/ 404 Not Found（任务不存在）

#### PUT /tasks/{task_id}
- 功能：更新指定ID的任务
- 路径参数：task_id（整数）
- 请求体：TaskUpdate模型
- 响应：更新后的任务信息
- 状态码：200 OK（成功）/ 404 Not Found（任务不存在）

#### DELETE /tasks/{task_id}
- 功能：删除指定ID的任务
- 路径参数：task_id（整数）
- 响应：删除的任务信息
- 状态码：200 OK（成功）/ 404 Not Found（任务不存在）

### 3. 错误处理

- 使用HTTPException处理错误情况
- 返回适当的HTTP状态码
- 提供清晰的错误信息

### 4. 数据验证

- 使用Pydantic模型进行输入验证
- 设置适当的字段约束（长度、范围等）
- 处理验证错误

## 安装和运行

1. 安装依赖：
```bash
pip install fastapi uvicorn pydantic
```

2. 运行服务器：
```bash
uvicorn main:app --reload
```

3. 访问API文档：
```
http://localhost:8000/docs
```

## 测试建议

1. 使用FastAPI自动生成的文档界面测试所有端点
2. 测试正常情况和错误情况
3. 验证数据验证是否正常工作
4. 检查返回的状态码是否正确

## 扩展挑战（可选）

1. 添加任务搜索功能（按标题或描述搜索）
2. 添加任务筛选功能（按完成状态或优先级筛选）
3. 添加分页功能
4. 添加任务统计端点
5. 实现任务批量操作

## 参考资源

- [FastAPI官方文档](https://fastapi.tiangolo.com/)
- [Pydantic文档](https://pydantic-docs.helpmanual.io/)
- [HTTP状态码参考](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)