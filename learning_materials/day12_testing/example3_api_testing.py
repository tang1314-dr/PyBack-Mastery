"""
示例3：API测试

本示例展示：
- FastAPI应用测试
- HTTP客户端测试
- 异步API测试
- 数据库集成测试

运行方式：
pytest example3_api_testing.py -v

依赖安装：
pip install fastapi httpx pytest-asyncio
"""

import pytest
import httpx
from fastapi import FastAPI, HTTPException, Depends
from fastapi.testclient import TestClient
from pydantic import BaseModel
from typing import List, Optional
import asyncio
from datetime import datetime


# FastAPI应用和模型定义
app = FastAPI(title="用户管理API", version="1.0.0")

class UserCreate(BaseModel):
    """用户创建模型"""
    username: str
    email: str
    age: Optional[int] = None

class UserResponse(BaseModel):
    """用户响应模型"""
    id: int
    username: str
    email: str
    age: Optional[int] = None
    created_at: datetime
    is_active: bool

class UserUpdate(BaseModel):
    """用户更新模型"""
    username: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None
    is_active: Optional[bool] = None

# 模拟数据库
users_db = {}
next_user_id = 1

def get_next_id():
    """获取下一个用户ID"""
    global next_user_id
    current_id = next_user_id
    next_user_id += 1
    return current_id

def reset_database():
    """重置数据库"""
    global users_db, next_user_id
    users_db.clear()
    next_user_id = 1

# API路由
@app.get("/")
async def root():
    """根路径"""
    return {"message": "用户管理API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "users_count": len(users_db)
    }

@app.post("/users", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate):
    """创建用户"""
    # 检查用户名是否已存在
    for existing_user in users_db.values():
        if existing_user["username"] == user.username:
            raise HTTPException(status_code=400, detail="用户名已存在")
    
    # 检查邮箱是否已存在
    for existing_user in users_db.values():
        if existing_user["email"] == user.email:
            raise HTTPException(status_code=400, detail="邮箱已存在")
    
    # 创建新用户
    user_id = get_next_id()
    new_user = {
        "id": user_id,
        "username": user.username,
        "email": user.email,
        "age": user.age,
        "created_at": datetime.now(),
        "is_active": True
    }
    users_db[user_id] = new_user
    return new_user

@app.get("/users", response_model=List[UserResponse])
async def get_users(skip: int = 0, limit: int = 100):
    """获取用户列表"""
    users_list = list(users_db.values())
    return users_list[skip:skip + limit]

@app.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    """获取单个用户"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="用户不存在")
    return users_db[user_id]

@app.put("/users/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user_update: UserUpdate):
    """更新用户"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    user = users_db[user_id]
    
    # 检查用户名冲突
    if user_update.username and user_update.username != user["username"]:
        for existing_user in users_db.values():
            if existing_user["username"] == user_update.username:
                raise HTTPException(status_code=400, detail="用户名已存在")
    
    # 更新字段
    if user_update.username is not None:
        user["username"] = user_update.username
    if user_update.email is not None:
        user["email"] = user_update.email
    if user_update.age is not None:
        user["age"] = user_update.age
    if user_update.is_active is not None:
        user["is_active"] = user_update.is_active
    
    return user

@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    """删除用户"""
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    deleted_user = users_db.pop(user_id)
    return {"message": "用户已删除", "deleted_user": deleted_user}

@app.get("/users/search/by-age")
async def search_users_by_age(min_age: int = 0, max_age: int = 150):
    """按年龄搜索用户"""
    matching_users = []
    for user in users_db.values():
        if user["age"] is not None and min_age <= user["age"] <= max_age:
            matching_users.append(user)
    return matching_users

@app.get("/stats")
async def get_stats():
    """获取统计信息"""
    total_users = len(users_db)
    active_users = sum(1 for user in users_db.values() if user["is_active"])
    
    ages = [user["age"] for user in users_db.values() if user["age"] is not None]
    avg_age = sum(ages) / len(ages) if ages else None
    
    return {
        "total_users": total_users,
        "active_users": active_users,
        "inactive_users": total_users - active_users,
        "average_age": round(avg_age, 2) if avg_age else None
    }

# 测试客户端
client = TestClient(app)

# 测试Fixture
@pytest.fixture(autouse=True)
def reset_test_database():
    """每个测试前重置数据库"""
    reset_database()

@pytest.fixture
def sample_user_data():
    """示例用户数据"""
    return {
        "username": "testuser",
        "email": "test@example.com",
        "age": 25
    }

@pytest.fixture
def multiple_users_data():
    """多个用户数据"""
    return [
        {"username": "alice", "email": "alice@example.com", "age": 30},
        {"username": "bob", "email": "bob@example.com", "age": 25},
        {"username": "charlie", "email": "charlie@example.com", "age": 35}
    ]

@pytest.fixture
def created_user(sample_user_data):
    """创建一个用户并返回响应"""
    response = client.post("/users", json=sample_user_data)
    return response.json()

# 基本API测试
def test_root_endpoint():
    """测试根路径"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "用户管理API"
    assert data["version"] == "1.0.0"

def test_health_check():
    """测试健康检查"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert "users_count" in data

# 用户创建测试
def test_create_user(sample_user_data):
    """测试创建用户"""
    response = client.post("/users", json=sample_user_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["username"] == sample_user_data["username"]
    assert data["email"] == sample_user_data["email"]
    assert data["age"] == sample_user_data["age"]
    assert data["is_active"] is True
    assert "id" in data
    assert "created_at" in data

def test_create_user_minimal():
    """测试创建最小用户信息"""
    user_data = {
        "username": "minimaluser",
        "email": "minimal@example.com"
    }
    response = client.post("/users", json=user_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["username"] == "minimaluser"
    assert data["email"] == "minimal@example.com"
    assert data["age"] is None

def test_create_user_duplicate_username(sample_user_data):
    """测试创建重复用户名"""
    # 创建第一个用户
    client.post("/users", json=sample_user_data)
    
    # 尝试创建相同用户名的用户
    duplicate_data = {
        "username": sample_user_data["username"],
        "email": "different@example.com"
    }
    response = client.post("/users", json=duplicate_data)
    assert response.status_code == 400
    assert "用户名已存在" in response.json()["detail"]

def test_create_user_duplicate_email(sample_user_data):
    """测试创建重复邮箱"""
    # 创建第一个用户
    client.post("/users", json=sample_user_data)
    
    # 尝试创建相同邮箱的用户
    duplicate_data = {
        "username": "differentuser",
        "email": sample_user_data["email"]
    }
    response = client.post("/users", json=duplicate_data)
    assert response.status_code == 400
    assert "邮箱已存在" in response.json()["detail"]

def test_create_user_invalid_data():
    """测试创建用户时的无效数据"""
    # 缺少必需字段
    response = client.post("/users", json={"username": "test"})
    assert response.status_code == 422
    
    # 空用户名
    response = client.post("/users", json={"username": "", "email": "test@example.com"})
    assert response.status_code == 422

# 用户查询测试
def test_get_empty_users():
    """测试获取空用户列表"""
    response = client.get("/users")
    assert response.status_code == 200
    assert response.json() == []

def test_get_users(multiple_users_data):
    """测试获取用户列表"""
    # 创建多个用户
    for user_data in multiple_users_data:
        client.post("/users", json=user_data)
    
    response = client.get("/users")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 3
    usernames = [user["username"] for user in data]
    assert "alice" in usernames
    assert "bob" in usernames
    assert "charlie" in usernames

def test_get_users_with_pagination(multiple_users_data):
    """测试用户列表分页"""
    # 创建多个用户
    for user_data in multiple_users_data:
        client.post("/users", json=user_data)
    
    # 测试分页
    response = client.get("/users?skip=1&limit=2")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 2

def test_get_user_by_id(created_user):
    """测试根据ID获取用户"""
    user_id = created_user["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == user_id
    assert data["username"] == created_user["username"]

def test_get_nonexistent_user():
    """测试获取不存在的用户"""
    response = client.get("/users/999")
    assert response.status_code == 404
    assert "用户不存在" in response.json()["detail"]

# 用户更新测试
def test_update_user(created_user):
    """测试更新用户"""
    user_id = created_user["id"]
    update_data = {
        "username": "updateduser",
        "age": 30,
        "is_active": False
    }
    
    response = client.put(f"/users/{user_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["username"] == "updateduser"
    assert data["age"] == 30
    assert data["is_active"] is False
    assert data["email"] == created_user["email"]  # 未更新的字段保持不变

def test_update_user_partial(created_user):
    """测试部分更新用户"""
    user_id = created_user["id"]
    update_data = {"age": 35}
    
    response = client.put(f"/users/{user_id}", json=update_data)
    assert response.status_code == 200
    
    data = response.json()
    assert data["age"] == 35
    assert data["username"] == created_user["username"]  # 保持不变

def test_update_nonexistent_user():
    """测试更新不存在的用户"""
    update_data = {"username": "newname"}
    response = client.put("/users/999", json=update_data)
    assert response.status_code == 404

def test_update_user_duplicate_username(multiple_users_data):
    """测试更新用户名冲突"""
    # 创建两个用户
    user1_response = client.post("/users", json=multiple_users_data[0])
    user2_response = client.post("/users", json=multiple_users_data[1])
    
    user1_id = user1_response.json()["id"]
    user2_id = user2_response.json()["id"]
    
    # 尝试将user2的用户名改为user1的用户名
    update_data = {"username": multiple_users_data[0]["username"]}
    response = client.put(f"/users/{user2_id}", json=update_data)
    assert response.status_code == 400
    assert "用户名已存在" in response.json()["detail"]

# 用户删除测试
def test_delete_user(created_user):
    """测试删除用户"""
    user_id = created_user["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "deleted_user" in data
    assert data["deleted_user"]["id"] == user_id
    
    # 验证用户已被删除
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 404

def test_delete_nonexistent_user():
    """测试删除不存在的用户"""
    response = client.delete("/users/999")
    assert response.status_code == 404

# 搜索和统计测试
def test_search_users_by_age(multiple_users_data):
    """测试按年龄搜索用户"""
    # 创建用户
    for user_data in multiple_users_data:
        client.post("/users", json=user_data)
    
    # 搜索25-30岁的用户
    response = client.get("/users/search/by-age?min_age=25&max_age=30")
    assert response.status_code == 200
    
    data = response.json()
    assert len(data) == 2  # alice(30) 和 bob(25)
    ages = [user["age"] for user in data]
    assert all(25 <= age <= 30 for age in ages)

def test_get_stats(multiple_users_data):
    """测试获取统计信息"""
    # 创建用户
    for user_data in multiple_users_data:
        client.post("/users", json=user_data)
    
    # 将一个用户设为非活跃
    users_response = client.get("/users")
    first_user_id = users_response.json()[0]["id"]
    client.put(f"/users/{first_user_id}", json={"is_active": False})
    
    response = client.get("/stats")
    assert response.status_code == 200
    
    data = response.json()
    assert data["total_users"] == 3
    assert data["active_users"] == 2
    assert data["inactive_users"] == 1
    assert data["average_age"] == 30.0  # (30 + 25 + 35) / 3

# 异步测试示例
@pytest.mark.asyncio
async def test_async_api_call():
    """测试异步API调用"""
    async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "用户管理API"

@pytest.mark.asyncio
async def test_async_user_creation():
    """测试异步用户创建"""
    user_data = {
        "username": "asyncuser",
        "email": "async@example.com",
        "age": 28
    }
    
    async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/users", json=user_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["username"] == "asyncuser"

# 并发测试
@pytest.mark.asyncio
async def test_concurrent_user_creation():
    """测试并发用户创建"""
    async def create_user(username, email):
        async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
            response = await ac.post("/users", json={
                "username": username,
                "email": email,
                "age": 25
            })
            return response
    
    # 并发创建多个用户
    tasks = [
        create_user(f"user{i}", f"user{i}@example.com")
        for i in range(5)
    ]
    
    responses = await asyncio.gather(*tasks)
    
    # 验证所有请求都成功
    for response in responses:
        assert response.status_code == 201
    
    # 验证用户都被创建
    async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/users")
        users = response.json()
        assert len(users) == 5

# 错误处理测试
def test_invalid_json():
    """测试无效JSON"""
    response = client.post(
        "/users",
        data="invalid json",
        headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 422

def test_missing_content_type():
    """测试缺少Content-Type"""
    response = client.post("/users", data='{"username": "test"}')
    # FastAPI会自动处理，但我们可以测试行为
    assert response.status_code in [200, 201, 422]

# 集成测试
def test_complete_user_lifecycle():
    """测试完整的用户生命周期"""
    # 1. 创建用户
    user_data = {
        "username": "lifecycleuser",
        "email": "lifecycle@example.com",
        "age": 30
    }
    create_response = client.post("/users", json=user_data)
    assert create_response.status_code == 201
    user = create_response.json()
    user_id = user["id"]
    
    # 2. 获取用户
    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 200
    assert get_response.json()["username"] == "lifecycleuser"
    
    # 3. 更新用户
    update_response = client.put(f"/users/{user_id}", json={"age": 31})
    assert update_response.status_code == 200
    assert update_response.json()["age"] == 31
    
    # 4. 验证更新
    get_response2 = client.get(f"/users/{user_id}")
    assert get_response2.json()["age"] == 31
    
    # 5. 删除用户
    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 200
    
    # 6. 验证删除
    get_response3 = client.get(f"/users/{user_id}")
    assert get_response3.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])