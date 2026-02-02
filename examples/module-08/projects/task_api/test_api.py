"""
任务管理API测试文件

使用pytest和httpx测试API端点

安装依赖：
pip install pytest httpx

运行测试：
pytest test_api.py -v
"""

import pytest
import httpx
from fastapi.testclient import TestClient
import sys
import os

# 添加solution目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'solution'))

from main import app

# 创建测试客户端
client = TestClient(app)

class TestTaskAPI:
    """任务API测试类"""
    
    def setup_method(self):
        """每个测试方法前的设置"""
        # 清空任务数据
        client.delete("/tasks")
    
    def test_root_endpoint(self):
        """测试根路径端点"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
    
    def test_get_empty_tasks(self):
        """测试获取空任务列表"""
        response = client.get("/tasks")
        assert response.status_code == 200
        assert response.json() == []
    
    def test_create_task(self):
        """测试创建任务"""
        task_data = {
            "title": "测试任务",
            "description": "这是一个测试任务",
            "priority": 3
        }
        
        response = client.post("/tasks", json=task_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert data["priority"] == task_data["priority"]
        assert data["completed"] == False
        assert "id" in data
        assert "created_at" in data
    
    def test_create_task_minimal(self):
        """测试创建最小任务（只有标题）"""
        task_data = {"title": "最小任务"}
        
        response = client.post("/tasks", json=task_data)
        assert response.status_code == 201
        
        data = response.json()
        assert data["title"] == "最小任务"
        assert data["description"] is None
        assert data["priority"] == 1
        assert data["completed"] == False
    
    def test_create_task_validation_error(self):
        """测试创建任务时的验证错误"""
        # 空标题
        response = client.post("/tasks", json={"title": ""})
        assert response.status_code == 422
        
        # 标题过长
        response = client.post("/tasks", json={"title": "x" * 101})
        assert response.status_code == 422
        
        # 优先级超出范围
        response = client.post("/tasks", json={"title": "测试", "priority": 6})
        assert response.status_code == 422
    
    def test_get_task_by_id(self):
        """测试根据ID获取任务"""
        # 先创建一个任务
        task_data = {"title": "测试任务", "description": "测试描述"}
        create_response = client.post("/tasks", json=task_data)
        task_id = create_response.json()["id"]
        
        # 获取任务
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
    
    def test_get_nonexistent_task(self):
        """测试获取不存在的任务"""
        response = client.get("/tasks/999")
        assert response.status_code == 404
        
        data = response.json()
        assert "detail" in data
        assert "999" in data["detail"]
    
    def test_update_task(self):
        """测试更新任务"""
        # 先创建一个任务
        task_data = {"title": "原始任务", "priority": 1}
        create_response = client.post("/tasks", json=task_data)
        task_id = create_response.json()["id"]
        
        # 更新任务
        update_data = {
            "title": "更新后的任务",
            "description": "新增描述",
            "priority": 5,
            "completed": True
        }
        
        response = client.put(f"/tasks/{task_id}", json=update_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["id"] == task_id
        assert data["title"] == update_data["title"]
        assert data["description"] == update_data["description"]
        assert data["priority"] == update_data["priority"]
        assert data["completed"] == update_data["completed"]
        assert "updated_at" in data
    
    def test_partial_update_task(self):
        """测试部分更新任务"""
        # 先创建一个任务
        task_data = {"title": "原始任务", "description": "原始描述", "priority": 1}
        create_response = client.post("/tasks", json=task_data)
        task_id = create_response.json()["id"]
        
        # 只更新标题
        update_data = {"title": "只更新标题"}
        
        response = client.put(f"/tasks/{task_id}", json=update_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["title"] == "只更新标题"
        assert data["description"] == "原始描述"  # 保持不变
        assert data["priority"] == 1  # 保持不变
    
    def test_update_nonexistent_task(self):
        """测试更新不存在的任务"""
        update_data = {"title": "更新不存在的任务"}
        response = client.put("/tasks/999", json=update_data)
        assert response.status_code == 404
    
    def test_delete_task(self):
        """测试删除任务"""
        # 先创建一个任务
        task_data = {"title": "待删除任务"}
        create_response = client.post("/tasks", json=task_data)
        task_id = create_response.json()["id"]
        
        # 删除任务
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "deleted_task" in data
        assert data["deleted_task"]["id"] == task_id
        
        # 验证任务已被删除
        get_response = client.get(f"/tasks/{task_id}")
        assert get_response.status_code == 404
    
    def test_delete_nonexistent_task(self):
        """测试删除不存在的任务"""
        response = client.delete("/tasks/999")
        assert response.status_code == 404
    
    def test_get_tasks_after_operations(self):
        """测试CRUD操作后获取任务列表"""
        # 创建多个任务
        tasks_data = [
            {"title": "任务1", "priority": 1},
            {"title": "任务2", "priority": 2},
            {"title": "任务3", "priority": 3}
        ]
        
        created_ids = []
        for task_data in tasks_data:
            response = client.post("/tasks", json=task_data)
            created_ids.append(response.json()["id"])
        
        # 获取所有任务
        response = client.get("/tasks")
        assert response.status_code == 200
        
        data = response.json()
        assert len(data) == 3
        
        # 验证任务内容
        titles = [task["title"] for task in data]
        assert "任务1" in titles
        assert "任务2" in titles
        assert "任务3" in titles
    
    def test_task_stats(self):
        """测试任务统计功能"""
        # 创建一些任务
        client.post("/tasks", json={"title": "任务1", "completed": False})
        client.post("/tasks", json={"title": "任务2", "completed": True})
        client.post("/tasks", json={"title": "任务3", "completed": False})
        
        response = client.get("/tasks/stats")
        assert response.status_code == 200
        
        data = response.json()
        assert data["total_tasks"] == 3
        assert data["completed_tasks"] == 1
        assert data["pending_tasks"] == 2
        assert data["completion_rate"] == 33.33
    
    def test_search_tasks(self):
        """测试任务搜索功能"""
        # 创建测试任务
        client.post("/tasks", json={"title": "Python学习", "description": "学习Python基础", "priority": 3})
        client.post("/tasks", json={"title": "FastAPI项目", "description": "构建API", "priority": 5, "completed": True})
        client.post("/tasks", json={"title": "数据库设计", "description": "设计数据库结构", "priority": 3})
        
        # 按关键词搜索
        response = client.get("/tasks/search?q=Python")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["title"] == "Python学习"
        
        # 按完成状态筛选
        response = client.get("/tasks/search?completed=true")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["completed"] == True
        
        # 按优先级筛选
        response = client.get("/tasks/search?priority=3")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_toggle_task_completion(self):
        """测试切换任务完成状态"""
        # 创建任务
        task_data = {"title": "测试切换", "completed": False}
        create_response = client.post("/tasks", json=task_data)
        task_id = create_response.json()["id"]
        
        # 切换为完成
        response = client.patch(f"/tasks/{task_id}/toggle")
        assert response.status_code == 200
        assert response.json()["completed"] == True
        
        # 再次切换为未完成
        response = client.patch(f"/tasks/{task_id}/toggle")
        assert response.status_code == 200
        assert response.json()["completed"] == False
    
    def test_health_check(self):
        """测试健康检查端点"""
        response = client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
        assert "tasks_count" in data

if __name__ == "__main__":
    pytest.main([__file__, "-v"])