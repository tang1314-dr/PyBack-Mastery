"""
OpenAPI文档生成示例
演示如何在FastAPI中生成详细的API文档

OpenAPI特性：
1. 自动生成API文档
2. 交互式API测试界面
3. 详细的请求/响应模式
4. 示例数据和错误处理
5. 认证和安全配置

安装依赖：
pip install fastapi uvicorn

运行方式：
uvicorn 05_openapi_documentation:app --reload
"""

from fastapi import FastAPI, HTTPException, Depends, status, Query, Path, Body
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

# 创建FastAPI应用，配置详细的元数据
app = FastAPI(
    title="完整的API文档示例",
    description="""
    这是一个展示如何创建详细API文档的示例应用。

    ## 功能特性

    * **用户管理**: 创建、查询、更新用户信息
    * **文章管理**: 发布、编辑、删除文章
    * **认证系统**: JWT令牌认证
    * **权限控制**: 基于角色的访问控制

    ## 认证

    使用Bearer令牌进行认证：

    ```
    Authorization: Bearer <your-token>
    ```

    ## 版本信息

    当前API版本: **1.0.0**

    更新日志请查看 [GitHub Releases](https://github.com/example/api/releases)
    """,
    version="1.0.0",
    terms_of_service="https://example.com/terms/",
    contact={
        "name": "API支持团队",
        "url": "https://example.com/contact/",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
    servers=[
        {
            "url": "https://api.example.com",
            "description": "生产环境"
        },
        {
            "url": "https://staging-api.example.com",
            "description": "测试环境"
        },
        {
            "url": "http://localhost:8000",
            "description": "开发环境"
        }
    ]
)

# 安全配置
security = HTTPBearer()

# 枚举类型
class UserRole(str, Enum):
    """用户角色枚举"""
    admin = "admin"
    moderator = "moderator"
    user = "user"

class PostStatus(str, Enum):
    """文章状态枚举"""
    draft = "draft"
    published = "published"
    archived = "archived"

# 数据模型，包含详细的文档和示例
class User(BaseModel):
    """
    用户信息模型
    
    包含用户的基本信息和权限设置
    """
    id: int = Field(..., description="用户唯一标识符", example=1)
    username: str = Field(
        ..., 
        min_length=3, 
        max_length=50, 
        description="用户名，3-50个字符",
        example="john_doe"
    )
    email: EmailStr = Field(..., description="用户邮箱地址", example="john@example.com")
    full_name: Optional[str] = Field(
        None, 
        max_length=100, 
        description="用户全名",
        example="John Doe"
    )
    role: UserRole = Field(
        UserRole.user, 
        description="用户角色",
        example=UserRole.user
    )
    is_active: bool = Field(True, description="用户是否激活", example=True)
    created_at: datetime = Field(..., description="创建时间", example="2023-01-15T10:30:00")
    
    class Config:
        schema_extra = {
            "example": {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "full_name": "John Doe",
                "role": "user",
                "is_active": True,
                "created_at": "2023-01-15T10:30:00"
            }
        }

class UserCreate(BaseModel):
    """用户创建请求模型"""
    username: str = Field(
        ..., 
        min_length=3, 
        max_length=50,
        description="用户名，必须唯一",
        example="new_user"
    )
    email: EmailStr = Field(..., description="邮箱地址，必须唯一", example="newuser@example.com")
    full_name: Optional[str] = Field(None, max_length=100, example="New User")
    password: str = Field(
        ..., 
        min_length=8,
        description="密码，至少8个字符",
        example="securepassword123"
    )

class UserUpdate(BaseModel):
    """用户更新请求模型"""
    full_name: Optional[str] = Field(None, max_length=100, example="Updated Name")
    email: Optional[EmailStr] = Field(None, example="updated@example.com")

class Post(BaseModel):
    """文章信息模型"""
    id: int = Field(..., description="文章唯一标识符", example=1)
    title: str = Field(..., description="文章标题", example="我的第一篇文章")
    content: str = Field(..., description="文章内容", example="这是文章的内容...")
    status: PostStatus = Field(..., description="文章状态", example=PostStatus.published)
    author_id: int = Field(..., description="作者ID", example=1)
    author: User = Field(..., description="作者信息")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")

class PostCreate(BaseModel):
    """文章创建请求模型"""
    title: str = Field(
        ..., 
        min_length=1, 
        max_length=200,
        description="文章标题",
        example="如何使用FastAPI"
    )
    content: str = Field(..., description="文章内容", example="FastAPI是一个现代的Python Web框架...")
    status: PostStatus = Field(PostStatus.draft, description="文章状态", example=PostStatus.draft)

class ErrorResponse(BaseModel):
    """错误响应模型"""
    error: Dict[str, Any] = Field(..., description="错误信息")
    
    class Config:
        schema_extra = {
            "example": {
                "error": {
                    "code": 404,
                    "message": "资源不存在",
                    "details": "请求的用户ID不存在",
                    "timestamp": "2023-01-15T10:30:00"
                }
            }
        }

class SuccessResponse(BaseModel):
    """成功响应模型"""
    message: str = Field(..., description="成功消息", example="操作成功完成")
    data: Optional[Dict[str, Any]] = Field(None, description="响应数据")

# 模拟数据
users_db = [
    {
        "id": 1,
        "username": "admin",
        "email": "admin@example.com",
        "full_name": "系统管理员",
        "role": UserRole.admin,
        "is_active": True,
        "created_at": datetime(2023, 1, 1)
    },
    {
        "id": 2,
        "username": "john_doe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "role": UserRole.user,
        "is_active": True,
        "created_at": datetime(2023, 1, 15)
    }
]

posts_db = [
    {
        "id": 1,
        "title": "FastAPI入门指南",
        "content": "FastAPI是一个现代、快速的Python Web框架...",
        "status": PostStatus.published,
        "author_id": 1,
        "created_at": datetime(2023, 1, 20),
        "updated_at": datetime(2023, 1, 20)
    }
]

# 依赖函数
async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> User:
    """
    获取当前认证用户
    
    从JWT令牌中解析用户信息
    """
    # 这里应该验证JWT令牌
    # 为了演示，我们返回一个模拟用户
    return User(**users_db[0])

# API端点，包含详细的文档
@app.post(
    "/users",
    response_model=User,
    status_code=status.HTTP_201_CREATED,
    tags=["用户管理"],
    summary="创建新用户",
    description="创建一个新的用户账户。用户名和邮箱必须唯一。",
    response_description="成功创建的用户信息",
    responses={
        201: {
            "description": "用户创建成功",
            "content": {
                "application/json": {
                    "example": {
                        "id": 3,
                        "username": "new_user",
                        "email": "newuser@example.com",
                        "full_name": "New User",
                        "role": "user",
                        "is_active": True,
                        "created_at": "2023-01-15T10:30:00"
                    }
                }
            }
        },
        400: {
            "description": "请求数据无效",
            "model": ErrorResponse,
            "content": {
                "application/json": {
                    "example": {
                        "error": {
                            "code": 400,
                            "message": "请求数据无效",
                            "details": "用户名已存在",
                            "timestamp": "2023-01-15T10:30:00"
                        }
                    }
                }
            }
        },
        409: {
            "description": "资源冲突",
            "model": ErrorResponse
        }
    }
)
async def create_user(
    user_data: UserCreate = Body(
        ...,
        description="用户创建数据",
        example={
            "username": "new_user",
            "email": "newuser@example.com",
            "full_name": "New User",
            "password": "securepassword123"
        }
    )
):
    """
    创建新用户
    
    创建一个新的用户账户。系统会自动验证：
    - 用户名的唯一性
    - 邮箱地址的唯一性和格式
    - 密码强度要求
    
    创建成功后，用户将获得默认的 'user' 角色。
    """
    # 检查用户名是否已存在
    if any(u["username"] == user_data.username for u in users_db):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "error": {
                    "code": 409,
                    "message": "用户名已存在",
                    "details": f"用户名 '{user_data.username}' 已被使用",
                    "timestamp": datetime.utcnow().isoformat()
                }
            }
        )
    
    # 创建新用户
    new_user = {
        "id": len(users_db) + 1,
        "username": user_data.username,
        "email": user_data.email,
        "full_name": user_data.full_name,
        "role": UserRole.user,
        "is_active": True,
        "created_at": datetime.utcnow()
    }
    
    users_db.append(new_user)
    return User(**new_user)

@app.get(
    "/users",
    response_model=List[User],
    tags=["用户管理"],
    summary="获取用户列表",
    description="获取系统中所有用户的列表，支持分页和筛选。",
    responses={
        200: {
            "description": "成功获取用户列表",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "id": 1,
                            "username": "admin",
                            "email": "admin@example.com",
                            "full_name": "系统管理员",
                            "role": "admin",
                            "is_active": True,
                            "created_at": "2023-01-01T00:00:00"
                        }
                    ]
                }
            }
        }
    }
)
async def get_users(
    skip: int = Query(
        0, 
        ge=0, 
        description="跳过的记录数，用于分页",
        example=0
    ),
    limit: int = Query(
        10, 
        ge=1, 
        le=100, 
        description="返回的记录数，最大100",
        example=10
    ),
    role: Optional[UserRole] = Query(
        None, 
        description="按角色筛选用户",
        example=UserRole.user
    ),
    is_active: Optional[bool] = Query(
        None, 
        description="按激活状态筛选用户",
        example=True
    )
):
    """
    获取用户列表
    
    支持以下查询参数：
    - **skip**: 分页偏移量
    - **limit**: 每页记录数
    - **role**: 按用户角色筛选
    - **is_active**: 按激活状态筛选
    
    返回符合条件的用户列表。
    """
    filtered_users = users_db
    
    # 按角色筛选
    if role:
        filtered_users = [u for u in filtered_users if u["role"] == role]
    
    # 按激活状态筛选
    if is_active is not None:
        filtered_users = [u for u in filtered_users if u["is_active"] == is_active]
    
    # 分页
    paginated_users = filtered_users[skip:skip + limit]
    
    return [User(**user) for user in paginated_users]

@app.get(
    "/users/{user_id}",
    response_model=User,
    tags=["用户管理"],
    summary="获取用户详情",
    description="根据用户ID获取特定用户的详细信息。",
    responses={
        200: {"description": "成功获取用户信息"},
        404: {
            "description": "用户不存在",
            "model": ErrorResponse,
            "content": {
                "application/json": {
                    "example": {
                        "error": {
                            "code": 404,
                            "message": "用户不存在",
                            "details": "用户ID 999 不存在",
                            "timestamp": "2023-01-15T10:30:00"
                        }
                    }
                }
            }
        }
    }
)
async def get_user(
    user_id: int = Path(
        ..., 
        gt=0, 
        description="用户的唯一标识符",
        example=1
    )
):
    """
    获取用户详情
    
    根据提供的用户ID返回用户的详细信息。
    
    如果用户不存在，将返回404错误。
    """
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": {
                    "code": 404,
                    "message": "用户不存在",
                    "details": f"用户ID {user_id} 不存在",
                    "timestamp": datetime.utcnow().isoformat()
                }
            }
        )
    
    return User(**user)

@app.put(
    "/users/{user_id}",
    response_model=User,
    tags=["用户管理"],
    summary="更新用户信息",
    description="更新指定用户的信息。需要认证。",
    dependencies=[Depends(security)],
    responses={
        200: {"description": "用户信息更新成功"},
        401: {"description": "未认证"},
        403: {"description": "权限不足"},
        404: {"description": "用户不存在", "model": ErrorResponse}
    }
)
async def update_user(
    user_id: int = Path(..., gt=0, description="用户ID"),
    user_data: UserUpdate = Body(..., description="更新的用户数据"),
    current_user: User = Depends(get_current_user)
):
    """
    更新用户信息
    
    允许更新用户的以下信息：
    - 全名
    - 邮箱地址
    
    **权限要求**：
    - 用户只能更新自己的信息
    - 管理员可以更新任何用户的信息
    """
    user = next((u for u in users_db if u["id"] == user_id), None)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )
    
    # 权限检查（简化版）
    if current_user.id != user_id and current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="权限不足"
        )
    
    # 更新用户信息
    update_data = user_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        user[field] = value
    
    return User(**user)

@app.delete(
    "/users/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["用户管理"],
    summary="删除用户",
    description="删除指定的用户账户。仅管理员可操作。",
    dependencies=[Depends(security)],
    responses={
        204: {"description": "用户删除成功"},
        401: {"description": "未认证"},
        403: {"description": "权限不足"},
        404: {"description": "用户不存在"}
    }
)
async def delete_user(
    user_id: int = Path(..., gt=0, description="要删除的用户ID"),
    current_user: User = Depends(get_current_user)
):
    """
    删除用户
    
    永久删除指定的用户账户。
    
    **⚠️ 警告**: 此操作不可逆！
    
    **权限要求**: 仅管理员可以删除用户账户。
    """
    if current_user.role != UserRole.admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="仅管理员可以删除用户"
        )
    
    user_index = next((i for i, u in enumerate(users_db) if u["id"] == user_id), None)
    if user_index is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )
    
    users_db.pop(user_index)

# 文章相关端点
@app.get(
    "/posts",
    response_model=List[Post],
    tags=["文章管理"],
    summary="获取文章列表",
    description="获取所有已发布的文章列表。"
)
async def get_posts(
    status: Optional[PostStatus] = Query(None, description="按状态筛选文章"),
    author_id: Optional[int] = Query(None, description="按作者筛选文章"),
    skip: int = Query(0, ge=0, description="分页偏移量"),
    limit: int = Query(10, ge=1, le=100, description="每页记录数")
):
    """获取文章列表"""
    # 为了演示，返回模拟数据
    mock_posts = []
    for post_data in posts_db:
        author = next(u for u in users_db if u["id"] == post_data["author_id"])
        post = {
            **post_data,
            "author": User(**author),
            "updated_at": post_data["created_at"]
        }
        mock_posts.append(Post(**post))
    
    return mock_posts

# 系统信息端点
@app.get(
    "/health",
    tags=["系统"],
    summary="健康检查",
    description="检查API服务的健康状态。",
    responses={
        200: {
            "description": "服务正常",
            "content": {
                "application/json": {
                    "example": {
                        "status": "healthy",
                        "timestamp": "2023-01-15T10:30:00",
                        "version": "1.0.0"
                    }
                }
            }
        }
    }
)
async def health_check():
    """
    健康检查端点
    
    返回API服务的当前状态和基本信息。
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0",
        "environment": "development"
    }

@app.get(
    "/",
    tags=["系统"],
    summary="API信息",
    description="获取API的基本信息和可用端点。"
)
async def root():
    """
    API根端点
    
    返回API的基本信息、版本和主要端点链接。
    """
    return {
        "name": "完整的API文档示例",
        "version": "1.0.0",
        "description": "演示如何创建详细API文档的示例应用",
        "documentation": {
            "swagger_ui": "/docs",
            "redoc": "/redoc",
            "openapi_json": "/openapi.json"
        },
        "endpoints": {
            "users": "/users",
            "posts": "/posts",
            "health": "/health"
        },
        "support": {
            "email": "support@example.com",
            "documentation": "https://example.com/docs"
        }
    }

# 自定义异常处理器
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """自定义HTTP异常处理器"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.status_code,
                "message": str(exc.detail),
                "timestamp": datetime.utcnow().isoformat(),
                "path": str(request.url)
            }
        }
    )

if __name__ == "__main__":
    import uvicorn
    print("启动OpenAPI文档示例服务器...")
    print("访问以下地址查看API文档：")
    print("- Swagger UI: http://localhost:8000/docs")
    print("- ReDoc: http://localhost:8000/redoc")
    print("- OpenAPI JSON: http://localhost:8000/openapi.json")
    uvicorn.run(app, host="0.0.0.0", port=8000)