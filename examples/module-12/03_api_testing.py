"""
示例3：API测试

展示API测试的方法：
- FastAPI测试
- HTTP客户端测试
- 异步测试

运行方式：
pytest 03_api_testing.py -v

依赖：
pip install fastapi httpx pytest-asyncio
"""

import pytest
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel
from typing import List


# FastAPI应用
app = FastAPI()

# 数据模型
class User(BaseModel):
    id: int
    name: str
    email: str

class UserCreate(BaseModel):
    name: str
    email: str

# 模拟数据库
users_db = {}
next_id = 1

# API路由
@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.post("/users", response_model=User)
async def create_user(user: UserCreate):
    global next_id
    new_user = User(id=next_id, name=user.name, email=user.email)
    users_db[next_id] = new_user
    next_id += 1
    return new_user

@app.get("/users", response_model=List[User])
async def get_users():
    return list(users_db.values())

@app.get("/users/{user_id}", response_model=User)
async def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="用户不存在")
    return users_db[user_id]

# 测试客户端
client = TestClient(app)

# 测试fixture
@pytest.fixture(autouse=True)
def reset_database():
    """每个测试前重置数据库"""
    global users_db, next_id
    users_db.clear()
    next_id = 1

# 同步API测试
def test_root():
    """测试根路径"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}

def test_create_user():
    """测试创建用户"""
    user_data = {"name": "Alice", "email": "alice@example.com"}
    response = client.post("/users", json=user_data)
    
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"
    assert "id" in data

def test_get_users():
    """测试获取用户列表"""
    # 先创建用户
    client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    client.post("/users", json={"name": "Bob", "email": "bob@example.com"})
    
    response = client.get("/users")
    assert response.status_code == 200
    
    users = response.json()
    assert len(users) == 2
    assert users[0]["name"] == "Alice"
    assert users[1]["name"] == "Bob"

def test_get_user_by_id():
    """测试根据ID获取用户"""
    # 创建用户
    create_response = client.post("/users", json={"name": "Alice", "email": "alice@example.com"})
    user_id = create_response.json()["id"]
    
    # 获取用户
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    
    user = response.json()
    assert user["name"] == "Alice"
    assert user["id"] == user_id

def test_get_nonexistent_user():
    """测试获取不存在的用户"""
    response = client.get("/users/999")
    assert response.status_code == 404
    assert "用户不存在" in response.json()["detail"]

# 异步API测试
@pytest.mark.asyncio
async def test_async_create_user():
    """异步测试创建用户"""
    async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post("/users", json={"name": "Charlie", "email": "charlie@example.com"})
        assert response.status_code == 200
        
        data = response.json()
        assert data["name"] == "Charlie"

@pytest.mark.asyncio
async def test_async_get_users():
    """异步测试获取用户列表"""
    async with httpx.AsyncClient(app=app, base_url="http://test") as ac:
        # 创建用户
        await ac.post("/users", json={"name": "Dave", "email": "dave@example.com"})
        
        # 获取用户列表
        response = await ac.get("/users")
        assert response.status_code == 200
        
        users = response.json()
        assert len(users) == 1
        assert users[0]["name"] == "Dave"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])