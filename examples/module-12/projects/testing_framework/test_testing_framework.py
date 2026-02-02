"""
测试框架项目的测试文件

运行测试：
pytest test_testing_framework.py -v

运行覆盖率测试：
pytest --cov=solution/src --cov-report=html test_testing_framework.py
"""

import pytest
import sys
import os
from datetime import datetime, timedelta

# 添加solution目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'solution'))

from src.task_manager import TaskManager
from src.models import Task, TaskStatus, Priority
from src.exceptions import TaskNotFoundError, InvalidTaskDataError, TaskStatusError


class TestTaskManager:
    """任务管理器测试类"""
    
    @pytest.fixture
    def task_manager(self):
        """任务管理器fixture"""
        return TaskManager()
    
    @pytest.fixture
    def sample_task_data(self):
        """示例任务数据"""
        return {
            'title': '学习Python测试',
            'description': '完成pytest和TDD的学习',
            'priority': Priority.HIGH,
            'due_date': datetime.now() + timedelta(days=7),
            'tags': ['学习', 'Python', '测试']
        }
    
    def test_create_task_manager(self, task_manager):
        """测试创建任务管理器"""
        assert task_manager is not None
        assert len(task_manager.get_all_tasks()) == 0
        assert task_manager.next_id == 1
    
    def test_add_task_basic(self, task_manager):
        """测试添加基本任务"""
        task = task_manager.add_task("测试任务")
        
        assert task is not None
        assert task.id == 1
        assert task.title == "测试任务"
        assert task.status == TaskStatus.PENDING
        assert task.priority == Priority.MEDIUM
        assert len(task_manager.get_all_tasks()) == 1
    
    def test_add_task_with_details(self, task_manager, sample_task_data):
        """测试添加详细任务"""
        task = task_manager.add_task(**sample_task_data)
        
        assert task.title == sample_task_data['title']
        assert task.description == sample_task_data['description']
        assert task.priority == sample_task_data['priority']
        assert task.due_date == sample_task_data['due_date']
        assert task.tags == sample_task_data['tags']
    
    def test_add_task_empty_title(self, task_manager):
        """测试添加空标题任务"""
        with pytest.raises(InvalidTaskDataError, match="任务标题不能为空"):
            task_manager.add_task("")
        
        with pytest.raises(InvalidTaskDataError, match="任务标题不能为空"):
            task_manager.add_task("   ")
    
    def test_get_task_by_id(self, task_manager):
        """测试根据ID获取任务"""
        task = task_manager.add_task("测试任务")
        retrieved_task = task_manager.get_task(task.id)
        
        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title
    
    def test_get_nonexistent_task(self, task_manager):
        """测试获取不存在的任务"""
        task = task_manager.get_task(999)
        assert task is None
    
    def test_update_task(self, task_manager):
        """测试更新任务"""
        task = task_manager.add_task("原始任务")
        
        updated_task = task_manager.update_task(
            task.id,
            title="更新后的任务",
            description="新的描述",
            priority=Priority.HIGH
        )
        
        assert updated_task.title == "更新后的任务"
        assert updated_task.description == "新的描述"
        assert updated_task.priority == Priority.HIGH
    
    def test_update_nonexistent_task(self, task_manager):
        """测试更新不存在的任务"""
        with pytest.raises(TaskNotFoundError, match="任务 999 不存在"):
            task_manager.update_task(999, title="新标题")
    
    def test_delete_task(self, task_manager):
        """测试删除任务"""
        task = task_manager.add_task("待删除任务")
        
        success = task_manager.delete_task(task.id)
        assert success is True
        
        # 验证任务已被删除
        assert task_manager.get_task(task.id) is None
        assert len(task_manager.get_all_tasks()) == 0
    
    def test_complete_task(self, task_manager):
        """测试完成任务"""
        task = task_manager.add_task("待完成任务")
        
        completed_task = task_manager.complete_task(task.id)
        
        assert completed_task.status == TaskStatus.COMPLETED
        assert completed_task.completed_at is not None
    
    def test_complete_already_completed_task(self, task_manager):
        """测试完成已完成的任务"""
        task = task_manager.add_task("任务")
        task_manager.complete_task(task.id)
        
        with pytest.raises(TaskStatusError, match="任务已经完成"):
            task_manager.complete_task(task.id)
    
    def test_get_tasks_by_status(self, task_manager):
        """测试根据状态获取任务"""
        task1 = task_manager.add_task("任务1")
        task2 = task_manager.add_task("任务2")
        task3 = task_manager.add_task("任务3")
        
        task_manager.complete_task(task1.id)
        task_manager.start_task(task2.id)
        
        completed_tasks = task_manager.get_tasks_by_status(TaskStatus.COMPLETED)
        in_progress_tasks = task_manager.get_tasks_by_status(TaskStatus.IN_PROGRESS)
        pending_tasks = task_manager.get_tasks_by_status(TaskStatus.PENDING)
        
        assert len(completed_tasks) == 1
        assert len(in_progress_tasks) == 1
        assert len(pending_tasks) == 1
    
    def test_search_tasks(self, task_manager):
        """测试搜索任务"""
        task_manager.add_task("学习Python", description="Python编程学习")
        task_manager.add_task("学习Java", description="Java编程学习")
        task_manager.add_task("写代码", description="完成项目开发")
        
        results = task_manager.search_tasks("学习")
        assert len(results) == 2
        
        results = task_manager.search_tasks("Python")
        assert len(results) == 1
        assert results[0].title == "学习Python"
    
    def test_get_overdue_tasks(self, task_manager):
        """测试获取过期任务"""
        # 创建过期任务
        past_date = datetime.now() - timedelta(days=1)
        task_manager.add_task("过期任务", due_date=past_date)
        
        # 创建未过期任务
        future_date = datetime.now() + timedelta(days=1)
        task_manager.add_task("未来任务", due_date=future_date)
        
        overdue_tasks = task_manager.get_overdue_tasks()
        assert len(overdue_tasks) == 1
        assert overdue_tasks[0].title == "过期任务"
    
    def test_get_statistics(self, task_manager):
        """测试获取统计信息"""
        # 创建不同状态的任务
        task1 = task_manager.add_task("任务1")
        task2 = task_manager.add_task("任务2")
        task3 = task_manager.add_task("任务3")
        
        task_manager.complete_task(task1.id)
        task_manager.start_task(task2.id)
        
        stats = task_manager.get_statistics()
        
        assert stats['total_tasks'] == 3
        assert stats['completed_tasks'] == 1
        assert stats['in_progress_tasks'] == 1
        assert stats['pending_tasks'] == 1
        assert stats['completion_rate'] == 33.33
    
    @pytest.mark.parametrize("priority,expected_count", [
        (Priority.HIGH, 1),
        (Priority.MEDIUM, 2),
        (Priority.LOW, 1),
        (Priority.URGENT, 0),
    ])
    def test_get_tasks_by_priority_parametrized(self, task_manager, priority, expected_count):
        """参数化测试优先级查询"""
        task_manager.add_task("高优先级任务", priority=Priority.HIGH)
        task_manager.add_task("中优先级任务1", priority=Priority.MEDIUM)
        task_manager.add_task("中优先级任务2", priority=Priority.MEDIUM)
        task_manager.add_task("低优先级任务", priority=Priority.LOW)
        
        tasks = task_manager.get_tasks_by_priority(priority)
        assert len(tasks) == expected_count


class TestTaskModel:
    """任务模型测试类"""
    
    def test_task_creation(self):
        """测试任务创建"""
        task = Task(
            id=1,
            title="测试任务",
            description="这是一个测试任务",
            priority=Priority.HIGH
        )
        
        assert task.id == 1
        assert task.title == "测试任务"
        assert task.description == "这是一个测试任务"
        assert task.priority == Priority.HIGH
        assert task.status == TaskStatus.PENDING
    
    def test_task_to_dict(self):
        """测试任务转字典"""
        task = Task(
            id=1,
            title="测试任务",
            description="测试描述",
            tags=["测试", "任务"]
        )
        
        task_dict = task.to_dict()
        
        assert task_dict['id'] == 1
        assert task_dict['title'] == "测试任务"
        assert task_dict['description'] == "测试描述"
        assert task_dict['tags'] == ["测试", "任务"]
        assert 'created_at' in task_dict
    
    def test_task_is_overdue(self):
        """测试任务过期检查"""
        # 过期任务
        past_date = datetime.now() - timedelta(days=1)
        overdue_task = Task(id=1, title="过期任务", due_date=past_date)
        assert overdue_task.is_overdue() is True
        
        # 未过期任务
        future_date = datetime.now() + timedelta(days=1)
        future_task = Task(id=2, title="未来任务", due_date=future_date)
        assert future_task.is_overdue() is False
        
        # 无截止日期任务
        no_due_task = Task(id=3, title="无截止日期")
        assert no_due_task.is_overdue() is False
        
        # 已完成的过期任务
        completed_overdue_task = Task(
            id=4, 
            title="已完成过期任务", 
            due_date=past_date,
            status=TaskStatus.COMPLETED
        )
        assert completed_overdue_task.is_overdue() is False


class TestTaskManagerIntegration:
    """任务管理器集成测试"""
    
    def test_complete_workflow(self):
        """测试完整工作流程"""
        task_manager = TaskManager()
        
        # 1. 创建任务
        task = task_manager.add_task(
            "完成项目",
            description="完成Python项目开发",
            priority=Priority.HIGH,
            due_date=datetime.now() + timedelta(days=7),
            tags=["项目", "Python"]
        )
        
        # 2. 开始任务
        task_manager.start_task(task.id)
        assert task.status == TaskStatus.IN_PROGRESS
        
        # 3. 更新任务
        task_manager.update_task(
            task.id,
            description="完成Python项目开发和测试"
        )
        assert "测试" in task.description
        
        # 4. 完成任务
        task_manager.complete_task(task.id)
        assert task.status == TaskStatus.COMPLETED
        assert task.completed_at is not None
        
        # 5. 验证统计
        stats = task_manager.get_statistics()
        assert stats['total_tasks'] == 1
        assert stats['completed_tasks'] == 1
        assert stats['completion_rate'] == 100.0


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--cov=solution/src", "--cov-report=html"])