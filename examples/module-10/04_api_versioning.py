"""
API版本控制示例
演示如何在FastAPI中实现API版本控制

版本控制策略：
1. URL路径版本控制 (/v1/users, /v2/users)
2. 请求头版本控制 (API-Version: 1.0)
3. 查询参数版本控制 (?version=1.0)

安装依赖：
pip install fastapi uvicorn

运行方式：
uvicorn 04_api_versioning:app --reload
"""

from fastapi import FastAPI, Header, Query, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from enum import Enum

app = FastAPI(
    title="API版本控制示例",
    description="演示不同的API版本控制策略",
    version="2.0.0"
)

# 数据模型
class UserV1(BaseModel):
    """用户模型 v1.0 - 简化版本"""
    id: int
    name: str
    email: str

class UserV2(BaseModel):
    """用户模型 v2.0 - 增强版本"""
    id: int
    username: str
    email: str
    full_name: Optional[str] = None
    profile: Optional[dict] = None
    created_at: datetime
    is_active: bool = True

class APIVersion(str, Enum):
    V1 = "1.0"
    V2 = "2.0"

# 模拟数据
users_data = [
    {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "full_name": "John Doe",
        "profile": {"bio": "Software Developer", "location": "New York"},
        "created_at": datetime(2023, 1, 15),
        "is_active": True
    },
    {
        "id": 2,
        "username": "jane_smith",
        "email": "jane@example.com",
        "full_name": "Jane Smith",
        "profile": {"bio": "Product Manager", "location": "San Francisco"},
        "created_at": datetime(2023, 2, 20),
        "is_active": True
    }
]

# ===== 策略1: URL路径版本控制 =====

@app.get("/v1/users", response_model=List[UserV1], tags=["Version 1.0"])
async def get_users_v1():
    """
    获取用户列表 - API v1.0
    
    返回简化的用户信息，保持向后兼容性
    """
    # 转换为v1格式
    v1_users = []
    for user in users_data:
        v1_users.append({
            "id": user["id"],
            "name": user["full_name"] or user["username"],  # v1使用name字段
            "email": user["email"]
        })
    
    return v1_users

@app.get("/v2/users", response_model=List[UserV2], tags=["Version 2.0"])
async def get_users_v2():
    """
    获取用户列表 - API v2.0
    
    返回完整的用户信息，包含新增字段
    """
    return users_data

@app.get("/v1/users/{user_id}", response_model=UserV1, tags=["Version 1.0"])
async def get_user_v1(user_id: int):
    """获取单个用户 - API v1.0"""
    user = next((u for u in users_data if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    return {
        "id": user["id"],
        "name": user["full_name"] or user["username"],
        "email": user["email"]
    }

@app.get("/v2/users/{user_id}", response_model=UserV2, tags=["Version 2.0"])
async def get_user_v2(user_id: int):
    """获取单个用户 - API v2.0"""
    user = next((u for u in users_data if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    return user

# ===== 策略2: 请求头版本控制 =====

@app.get("/users", tags=["Header Versioning"])
async def get_users_header_version(
    api_version: Optional[str] = Header(None, alias="API-Version")
):
    """
    使用请求头进行版本控制
    
    Headers:
        API-Version: 1.0 或 2.0
    """
    if api_version == "2.0":
        return {
            "version": "2.0",
            "users": users_data,
            "features": ["full_profile", "activity_status", "timestamps"]
        }
    else:
        # 默认返回v1.0格式
        v1_users = []
        for user in users_data:
            v1_users.append({
                "id": user["id"],
                "name": user["full_name"] or user["username"],
                "email": user["email"]
            })
        
        return {
            "version": "1.0",
            "users": v1_users,
            "features": ["basic_info"]
        }

# ===== 策略3: 查询参数版本控制 =====

@app.get("/api/users", tags=["Query Parameter Versioning"])
async def get_users_query_version(
    version: APIVersion = Query(APIVersion.V1, description="API版本")
):
    """
    使用查询参数进行版本控制
    
    Parameters:
        version: 1.0 或 2.0
    """
    if version == APIVersion.V2:
        return {
            "api_version": version,
            "data": users_data,
            "metadata": {
                "total": len(users_data),
                "version_features": ["enhanced_profiles", "timestamps", "status_tracking"]
            }
        }
    else:
        # v1.0格式
        v1_users = []
        for user in users_data:
            v1_users.append({
                "id": user["id"],
                "name": user["full_name"] or user["username"],
                "email": user["email"]
            })
        
        return {
            "api_version": version,
            "data": v1_users,
            "metadata": {
                "total": len(v1_users),
                "version_features": ["basic_user_info"]
            }
        }

# ===== 策略4: 内容协商版本控制 =====

@app.get("/content-negotiation/users", tags=["Content Negotiation"])
async def get_users_content_negotiation(
    accept: Optional[str] = Header(None)
):
    """
    使用Accept头进行内容协商版本控制
    
    Headers:
        Accept: application/vnd.api.v1+json 或 application/vnd.api.v2+json
    """
    if accept and "v2" in accept:
        return {
            "content_type": "application/vnd.api.v2+json",
            "users": users_data
        }
    else:
        # 默认v1格式
        v1_users = []
        for user in users_data:
            v1_users.append({
                "id": user["id"],
                "name": user["full_name"] or user["username"],
                "email": user["email"]
            })
        
        return {
            "content_type": "application/vnd.api.v1+json",
            "users": v1_users
        }

# ===== 版本兼容性处理 =====

class VersionCompatibility:
    """版本兼容性处理器"""
    
    @staticmethod
    def convert_user_to_v1(user_v2: dict) -> dict:
        """将v2用户数据转换为v1格式"""
        return {
            "id": user_v2["id"],
            "name": user_v2["full_name"] or user_v2["username"],
            "email": user_v2["email"]
        }
    
    @staticmethod
    def convert_user_to_v2(user_v1: dict) -> dict:
        """将v1用户数据转换为v2格式（升级）"""
        return {
            "id": user_v1["id"],
            "username": user_v1.get("name", "").lower().replace(" ", "_"),
            "email": user_v1["email"],
            "full_name": user_v1.get("name"),
            "profile": None,
            "created_at": datetime.utcnow(),
            "is_active": True
        }

@app.get("/compatible/users", tags=["Version Compatibility"])
async def get_users_compatible(
    version: str = Query("1.0", description="请求的API版本"),
    format: str = Query("auto", description="响应格式：auto, v1, v2")
):
    """
    智能版本兼容性处理
    
    自动处理版本转换和兼容性
    """
    # 获取原始数据（假设内部总是使用最新版本）
    raw_data = users_data
    
    # 根据请求版本转换数据
    if version == "1.0" or format == "v1":
        converted_users = [
            VersionCompatibility.convert_user_to_v1(user) 
            for user in raw_data
        ]
        
        return {
            "api_version": "1.0",
            "users": converted_users,
            "compatibility_note": "数据已转换为v1.0格式"
        }
    
    elif version == "2.0" or format == "v2":
        return {
            "api_version": "2.0",
            "users": raw_data,
            "compatibility_note": "使用原生v2.0格式"
        }
    
    else:
        raise HTTPException(
            status_code=400,
            detail=f"不支持的API版本: {version}"
        )

# ===== 版本弃用处理 =====

@app.get("/deprecated/users", tags=["Deprecated"], deprecated=True)
async def get_users_deprecated():
    """
    已弃用的用户端点
    
    ⚠️ 此端点已弃用，请使用 /v2/users
    """
    return {
        "warning": "此API端点已弃用，将在v3.0中移除",
        "migration_guide": "请使用 /v2/users 替代",
        "sunset_date": "2024-12-31",
        "users": [
            VersionCompatibility.convert_user_to_v1(user) 
            for user in users_data
        ]
    }

# ===== 版本信息端点 =====

@app.get("/version", tags=["System"])
async def get_api_version():
    """获取API版本信息"""
    return {
        "current_version": "2.0",
        "supported_versions": ["1.0", "2.0"],
        "deprecated_versions": [],
        "sunset_schedule": {
            "v1.0": "2025-06-30",  # v1.0将在此日期后停止支持
        },
        "version_features": {
            "1.0": ["basic_user_management"],
            "2.0": ["enhanced_profiles", "activity_tracking", "advanced_search"]
        },
        "migration_guides": {
            "v1_to_v2": "/docs/migration/v1-to-v2"
        }
    }

@app.get("/version/compatibility", tags=["System"])
async def check_version_compatibility(
    client_version: str = Query(..., description="客户端使用的API版本")
):
    """检查版本兼容性"""
    supported_versions = ["1.0", "2.0"]
    
    if client_version not in supported_versions:
        return {
            "compatible": False,
            "message": f"版本 {client_version} 不受支持",
            "supported_versions": supported_versions,
            "recommended_action": "请升级到支持的版本"
        }
    
    # 检查是否为弃用版本
    deprecated_versions = []  # 当前没有弃用的版本
    
    if client_version in deprecated_versions:
        return {
            "compatible": True,
            "deprecated": True,
            "message": f"版本 {client_version} 已弃用",
            "sunset_date": "2025-06-30",
            "recommended_action": "请计划升级到最新版本"
        }
    
    return {
        "compatible": True,
        "deprecated": False,
        "message": f"版本 {client_version} 完全支持",
        "latest_version": "2.0"
    }

# ===== 根路径和文档 =====

@app.get("/", tags=["System"])
async def root():
    """API根路径"""
    return {
        "name": "API版本控制示例",
        "current_version": "2.0",
        "documentation": "/docs",
        "version_strategies": {
            "url_path": "/v1/users, /v2/users",
            "header": "API-Version: 1.0",
            "query_parameter": "?version=1.0",
            "content_negotiation": "Accept: application/vnd.api.v1+json"
        },
        "examples": {
            "v1_users": "/v1/users",
            "v2_users": "/v2/users",
            "header_version": "/users (with API-Version header)",
            "query_version": "/api/users?version=2.0"
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("启动API版本控制示例服务器...")
    print("访问 http://localhost:8000/docs 查看API文档")
    print("\n版本控制示例：")
    print("- URL路径: /v1/users, /v2/users")
    print("- 请求头: /users (API-Version: 2.0)")
    print("- 查询参数: /api/users?version=2.0")
    uvicorn.run(app, host="0.0.0.0", port=8000)