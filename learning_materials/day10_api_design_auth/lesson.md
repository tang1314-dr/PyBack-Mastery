# 第10天：API设计和认证授权

## 学习目标

通过本模块的学习，你将掌握：

1. **RESTful API设计原则**：理解REST架构风格的核心概念
2. **资源和URL设计**：学会设计清晰、一致的API结构
3. **API版本控制**：掌握API版本管理的最佳实践
4. **JWT令牌认证**：理解JWT的结构和使用场景
5. **密码安全存储**：学会安全地处理用户密码
6. **基于角色的访问控制（RBAC）**：实现细粒度的权限管理
7. **API文档生成**：使用OpenAPI/Swagger自动生成文档

## 1. RESTful API设计原则

### 1.1 REST架构风格

REST（Representational State Transfer）是一种软件架构风格，定义了一组约束条件和原则。

**核心原则：**

1. **客户端-服务器架构**：分离用户界面和数据存储
2. **无状态**：每个请求都包含处理该请求所需的所有信息
3. **可缓存**：响应应该明确标识是否可以缓存
4. **统一接口**：使用标准的HTTP方法和状态码
5. **分层系统**：架构可以由多个层次组成
6. **按需代码**（可选）：服务器可以向客户端发送可执行代码

### 1.2 HTTP方法的语义

```python
# GET - 获取资源
GET /users          # 获取用户列表
GET /users/123      # 获取ID为123的用户

# POST - 创建资源
POST /users         # 创建新用户

# PUT - 更新整个资源
PUT /users/123      # 更新ID为123的用户（完整更新）

# PATCH - 部分更新资源
PATCH /users/123    # 部分更新ID为123的用户

# DELETE - 删除资源
DELETE /users/123   # 删除ID为123的用户
```

### 1.3 HTTP状态码

```python
# 成功响应
200 OK              # 请求成功
201 Created         # 资源创建成功
204 No Content      # 请求成功，无返回内容

# 客户端错误
400 Bad Request     # 请求格式错误
401 Unauthorized    # 未认证
403 Forbidden       # 已认证但无权限
404 Not Found       # 资源不存在
409 Conflict        # 资源冲突

# 服务器错误
500 Internal Server Error  # 服务器内部错误
```

## 2. 资源和URL设计

### 2.1 资源命名规范

**使用名词，避免动词：**

```python
# 好的设计
GET /users
POST /users
GET /users/123/posts

# 不好的设计
GET /getUsers
POST /createUser
GET /getUserPosts
```

**使用复数形式：**

```python
# 推荐
/users
/posts
/comments

# 不推荐
/user
/post
/comment
```

### 2.2 嵌套资源

```python
# 表示从属关系
GET /users/123/posts        # 获取用户123的所有文章
POST /users/123/posts       # 为用户123创建文章
GET /posts/456/comments     # 获取文章456的所有评论
```

### 2.3 查询参数

```python
# 分页
GET /users?page=1&limit=10

# 筛选
GET /posts?status=published&author=john

# 排序
GET /products?sort=price&order=desc

# 搜索
GET /users?search=john&fields=username,email
```

## 3. API版本控制

### 3.1 版本控制策略

**URL路径版本控制：**

```python
# 版本1
GET /v1/users

# 版本2
GET /v2/users
```

**请求头版本控制：**

```python
# 使用Accept头
Accept: application/vnd.api+json;version=1

# 使用自定义头
API-Version: 1.0
```

### 3.2 版本兼容性

```python
from fastapi import FastAPI, Header
from typing import Optional

app = FastAPI()

@app.get("/users")
async def get_users(api_version: Optional[str] = Header(None, alias="API-Version")):
    if api_version == "2.0":
        # 返回v2格式
        return {"users": [], "version": "2.0", "total": 0}
    else:
        # 返回v1格式（默认）
        return [{"id": 1, "name": "John"}]
```

## 4. JWT令牌认证

### 4.1 JWT结构

JWT由三部分组成，用点（.）分隔：

```
Header.Payload.Signature
```

**Header（头部）：**
```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

**Payload（载荷）：**
```json
{
  "sub": "1234567890",
  "name": "John Doe",
  "iat": 1516239022,
  "exp": 1516242622
}
```

**Signature（签名）：**
```
HMACSHA256(
  base64UrlEncode(header) + "." +
  base64UrlEncode(payload),
  secret
)
```

### 4.2 JWT的优势

1. **无状态**：服务器不需要存储会话信息
2. **跨域支持**：可以在不同域名间使用
3. **移动友好**：适合移动应用
4. **信息丰富**：可以包含用户信息和权限

### 4.3 JWT最佳实践

```python
import jwt
from datetime import datetime, timedelta

class JWTManager:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.algorithm = "HS256"
    
    def create_token(self, user_data: dict, expires_in_minutes: int = 30):
        """创建JWT令牌"""
        payload = {
            "sub": str(user_data["id"]),  # 主题（用户ID）
            "username": user_data["username"],
            "role": user_data["role"],
            "iat": datetime.utcnow(),  # 签发时间
            "exp": datetime.utcnow() + timedelta(minutes=expires_in_minutes)  # 过期时间
        }
        
        return jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
    
    def verify_token(self, token: str):
        """验证JWT令牌"""
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            raise Exception("令牌已过期")
        except jwt.InvalidTokenError:
            raise Exception("无效的令牌")
```

## 5. 密码安全存储

### 5.1 密码哈希

**永远不要存储明文密码！**

```python
import bcrypt

class PasswordManager:
    @staticmethod
    def hash_password(password: str) -> str:
        """哈希密码"""
        # 生成盐值
        salt = bcrypt.gensalt()
        # 哈希密码
        hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
        return hashed.decode('utf-8')
    
    @staticmethod
    def verify_password(password: str, hashed_password: str) -> bool:
        """验证密码"""
        return bcrypt.checkpw(
            password.encode('utf-8'), 
            hashed_password.encode('utf-8')
        )
```

### 5.2 密码策略

```python
import re

def validate_password(password: str) -> tuple[bool, str]:
    """验证密码强度"""
    if len(password) < 8:
        return False, "密码长度至少8位"
    
    if not re.search(r"[a-z]", password):
        return False, "密码必须包含小写字母"
    
    if not re.search(r"[A-Z]", password):
        return False, "密码必须包含大写字母"
    
    if not re.search(r"\d", password):
        return False, "密码必须包含数字"
    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "密码必须包含特殊字符"
    
    return True, "密码强度合格"
```

## 6. 基于角色的访问控制（RBAC）

### 6.1 RBAC概念

RBAC是一种访问控制方法，通过角色来管理用户权限：

- **用户（User）**：系统的使用者
- **角色（Role）**：权限的集合
- **权限（Permission）**：对资源的操作权限
- **资源（Resource）**：系统中的对象

### 6.2 角色层次结构

```python
from enum import Enum

class UserRole(str, Enum):
    GUEST = "guest"          # 访客：只读权限
    USER = "user"            # 普通用户：基本操作
    MODERATOR = "moderator"  # 版主：内容管理
    ADMIN = "admin"          # 管理员：系统管理

# 角色权限映射
ROLE_PERMISSIONS = {
    UserRole.GUEST: ["read"],
    UserRole.USER: ["read", "write", "update_own"],
    UserRole.MODERATOR: ["read", "write", "update_own", "delete", "moderate"],
    UserRole.ADMIN: ["read", "write", "update_own", "delete", "moderate", "admin"]
}
```

### 6.3 权限检查装饰器

```python
from functools import wraps
from fastapi import HTTPException, status

def require_permission(required_permission: str):
    """权限检查装饰器"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            # 从kwargs中获取current_user
            current_user = kwargs.get('current_user')
            if not current_user:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="需要登录"
                )
            
            user_permissions = ROLE_PERMISSIONS.get(current_user.role, [])
            if required_permission not in user_permissions:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail=f"需要 {required_permission} 权限"
                )
            
            return await func(*args, **kwargs)
        return wrapper
    return decorator
```

## 7. API文档生成

### 7.1 OpenAPI规范

FastAPI自动生成符合OpenAPI规范的文档：

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="我的API",
    description="这是一个示例API",
    version="1.0.0",
    docs_url="/docs",      # Swagger UI
    redoc_url="/redoc"     # ReDoc
)

class User(BaseModel):
    """用户模型"""
    id: int
    username: str
    email: str
    
    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com"
            }
        }

@app.post("/users", response_model=User, tags=["用户管理"])
async def create_user(user: User):
    """
    创建新用户
    
    - **id**: 用户ID
    - **username**: 用户名
    - **email**: 邮箱地址
    """
    return user
```

### 7.2 文档增强

```python
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """自定义异常处理"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.status_code,
                "message": exc.detail,
                "timestamp": datetime.utcnow().isoformat()
            }
        }
    )

# 添加响应示例
@app.get(
    "/users/{user_id}",
    responses={
        200: {
            "description": "成功获取用户信息",
            "content": {
                "application/json": {
                    "example": {
                        "id": 1,
                        "username": "john_doe",
                        "email": "john@example.com"
                    }
                }
            }
        },
        404: {
            "description": "用户不存在",
            "content": {
                "application/json": {
                    "example": {
                        "error": {
                            "code": 404,
                            "message": "用户不存在"
                        }
                    }
                }
            }
        }
    }
)
async def get_user(user_id: int):
    """获取用户信息"""
    pass
```

## 8. 安全最佳实践

### 8.1 输入验证

```python
from pydantic import BaseModel, Field, validator
import re

class UserCreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    password: str = Field(..., min_length=8)
    
    @validator('username')
    def validate_username(cls, v):
        if not re.match(r'^[a-zA-Z0-9_]+$', v):
            raise ValueError('用户名只能包含字母、数字和下划线')
        return v
    
    @validator('password')
    def validate_password(cls, v):
        if not re.search(r'[A-Z]', v):
            raise ValueError('密码必须包含大写字母')
        if not re.search(r'[a-z]', v):
            raise ValueError('密码必须包含小写字母')
        if not re.search(r'\d', v):
            raise ValueError('密码必须包含数字')
        return v
```

### 8.2 速率限制

```python
from fastapi import FastAPI, Request, HTTPException
from collections import defaultdict
import time

app = FastAPI()

# 简单的内存速率限制器
rate_limiter = defaultdict(list)

def rate_limit(max_requests: int = 10, window_seconds: int = 60):
    """速率限制装饰器"""
    def decorator(func):
        async def wrapper(request: Request, *args, **kwargs):
            client_ip = request.client.host
            now = time.time()
            
            # 清理过期的请求记录
            rate_limiter[client_ip] = [
                req_time for req_time in rate_limiter[client_ip]
                if now - req_time < window_seconds
            ]
            
            # 检查是否超过限制
            if len(rate_limiter[client_ip]) >= max_requests:
                raise HTTPException(
                    status_code=429,
                    detail="请求过于频繁，请稍后再试"
                )
            
            # 记录当前请求
            rate_limiter[client_ip].append(now)
            
            return await func(request, *args, **kwargs)
        return wrapper
    return decorator
```

### 8.3 CORS配置

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # 生产环境中指定具体域名
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

## 9. 实践练习

### 练习1：设计RESTful API

为一个图书管理系统设计RESTful API，包括：
- 图书管理（增删改查）
- 作者管理
- 分类管理
- 借阅记录

### 练习2：实现JWT认证

实现一个完整的JWT认证系统：
- 用户注册和登录
- 令牌生成和验证
- 令牌刷新机制
- 登出功能

### 练习3：权限控制

为图书管理系统实现RBAC：
- 定义角色：管理员、图书管理员、普通用户
- 设计权限：查看、借阅、管理图书、管理用户
- 实现权限检查中间件

## 10. 总结

本模块学习了API设计和认证授权的核心概念：

1. **RESTful设计**：遵循REST原则设计清晰的API
2. **安全认证**：使用JWT实现无状态认证
3. **权限控制**：通过RBAC实现细粒度权限管理
4. **安全实践**：密码安全、输入验证、速率限制
5. **文档生成**：自动生成API文档

这些知识是构建现代Web应用的基础，掌握它们将帮助你开发安全、可维护的后端系统。

## 下一步

- 学习数据库高级特性（事务、索引、查询优化）
- 了解微服务架构和API网关
- 学习容器化部署（Docker、Kubernetes）
- 掌握监控和日志系统