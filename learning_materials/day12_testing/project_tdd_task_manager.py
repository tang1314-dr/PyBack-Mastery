"""
项目：使用TDD开发任务管理器

本项目演示测试驱动开发（TDD）的完整流程：
1. 编写失败的测试（红）
2. 编写最少的代码使测试通过（绿）
3. 重构代码（重构）

项目要求：
- 实现一个任务管理器类
- 支持添加、删除、完成任务
- 支持任务优先级和截止日期
- 支持任务搜索和过滤
- 使用TDD方法开发

运行测试：
pytest project_tdd_task_manager.py -v
"""

import pytest
from datetime import datetime, timedelta
from enum import Enum
from typing import List, Optional, Dict, Any
from dataclasses import dataclass, field


class Priority(Enum):
    """任务优先级枚举"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4


class TaskStatus(Enum):
    """任务状态枚举"""
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


@dataclass
class Task:
    """任务类"""
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: TaskStatus = TaskStatus.PENDING
    due_date: Optional[datetime] = None
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """转换为字典"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority.value,
            'status': self.status.value,
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'created_at': self.created_at.isoformat(),
            'completed_at': self.completed_at.isoformat() if self.completed_at else None,
            'tags': self.tags
        }
    
    def is_overdue(self) -> bool:
        """检查任务是否过期"""
        if not self.due_date or self.status == TaskStatus.COMPLETED:
            return False
        return datetime.now() > self.due_date


class TaskManager:
    """任务管理器类"""
    
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1
    
    def add_task(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        due_date: Optional[datetime] = None,
        tags: Optional[List[str]] = None
    ) -> Task:
        """添加任务"""
        if not title or not title.strip():
            raise ValueError("任务标题不能为空")
        
        task = Task(
            id=self.next_id,
            title=title.strip(),
            description=description.strip(),
            priority=priority,
            due_date=due_date,
            tags=tags or []
        )
        
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """获取任务"""
        return self.tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """获取所有任务"""
        return list(self.tasks.values())
    
    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Priority] = None,
        due_date: Optional[datetime] = None,
        tags: Optional[List[str]] = None
    ) -> Task:
        """更新任务"""
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"任务 {task_id} 不存在")
        
        if title is not None:
            if not title.strip():
                raise ValueError("任务标题不能为空")
            task.title = title.strip()
        
        if description is not None:
            task.description = description.strip()
        
        if priority is not None:
            task.priority = priority
        
        if due_date is not None:
            task.due_date = due_date
        
        if tags is not None:
            task.tags = tags
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """删除任务"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False
    
    def complete_task(self, task_id: int) -> Task:
        """完成任务"""
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise ValueError("任务已经完成")
        
        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.now()
        return task
    
    def start_task(self, task_id: int) -> Task:
        """开始任务"""
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise ValueError("已完成的任务不能重新开始")
        
        task.status = TaskStatus.IN_PROGRESS
        return task
    
    def cancel_task(self, task_id: int) -> Task:
        """取消任务"""
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise ValueError("已完成的任务不能取消")
        
        task.status = TaskStatus.CANCELLED
        return task
    
    def get_tasks_by_status(self, status: TaskStatus) -> List[Task]:
        """根据状态获取任务"""
        return [task for task in self.tasks.values() if task.status == status]
    
    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        """根据优先级获取任务"""
        return [task for task in self.tasks.values() if task.priority == priority]
    
    def get_overdue_tasks(self) -> List[Task]:
        """获取过期任务"""
        return [task for task in self.tasks.values() if task.is_overdue()]
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """搜索任务"""
        keyword = keyword.lower().strip()
        if not keyword:
            return []
        
        matching_tasks = []
        for task in self.tasks.values():
            if (keyword in task.title.lower() or 
                keyword in task.description.lower() or
                any(keyword in tag.lower() for tag in task.tags)):
                matching_tasks.append(task)
        
        return matching_tasks
    
    def get_tasks_by_tag(self, tag: str) -> List[Task]:
        """根据标签获取任务"""
        return [task for task in self.tasks.values() if tag in task.tags]
    
    def get_statistics(self) -> Dict[str, Any]:
        """获取统计信息"""
        total_tasks = len(self.tasks)
        if total_tasks == 0:
            return {
                'total_tasks': 0,
                'completed_tasks': 0,
                'pending_tasks': 0,
                'in_progress_tasks': 0,
                'cancelled_tasks': 0,
                'overdue_tasks': 0,
                'completion_rate': 0.0
            }
        
        completed_tasks = len(self.get_tasks_by_status(TaskStatus.COMPLETED))
        pending_tasks = len(self.get_tasks_by_status(TaskStatus.PENDING))
        in_progress_tasks = len(self.get_tasks_by_status(TaskStatus.IN_PROGRESS))
        cancelled_tasks = len(self.get_tasks_by_status(TaskStatus.CANCELLED))
        overdue_tasks = len(self.get_overdue_tasks())
        
        completion_rate = (completed_tasks / total_tasks) * 100
        
        return {
            'total_tasks': total_tasks,
            'completed_tasks': completed_tasks,
            'pending_tasks': pending_tasks,
            'in_progress_tasks': in_progress_tasks,
            'cancelled_tasks': cancelled_tasks,
            'overdue_tasks': overdue_tasks,
            'completion_rate': round(completion_rate, 2)
        }


# TDD测试用例
class TestTaskManagerTDD:
    """使用TDD方法测试任务管理器"""
    
    @pytest.fixture
    def task_manager(self):
        """任务管理器fixture"""
        return TaskManager()
    
    @pytest.fixture
    def sample_task_data(self):
        """示例任务数据"""
        return {
            'title': '学习Python',
            'description': '完成Python基础教程',
            'priority': Priority.HIGH,
            'due_date': datetime.now() + timedelta(days=7),
            'tags': ['学习', 'Python']
        }
    
    # 第1轮TDD：基本任务创建
    def test_create_task_manager(self):
        """测试创建任务管理器"""
        manager = TaskManager()
        assert manager is not None
        assert len(manager.get_all_tasks()) == 0
    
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
        with pytest.raises(ValueError, match="任务标题不能为空"):
            task_manager.add_task("")
        
        with pytest.raises(ValueError, match="任务标题不能为空"):
            task_manager.add_task("   ")
    
    def test_task_id_increment(self, task_manager):
        """测试任务ID自增"""
        task1 = task_manager.add_task("任务1")
        task2 = task_manager.add_task("任务2")
        task3 = task_manager.add_task("任务3")
        
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3
    
    # 第2轮TDD：任务查询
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
    
    def test_get_all_tasks(self, task_manager):
        """测试获取所有任务"""
        task_manager.add_task("任务1")
        task_manager.add_task("任务2")
        task_manager.add_task("任务3")
        
        all_tasks = task_manager.get_all_tasks()
        assert len(all_tasks) == 3
        
        titles = [task.title for task in all_tasks]
        assert "任务1" in titles
        assert "任务2" in titles
        assert "任务3" in titles
    
    # 第3轮TDD：任务更新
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
        with pytest.raises(ValueError, match="任务 999 不存在"):
            task_manager.update_task(999, title="新标题")
    
    def test_update_task_empty_title(self, task_manager):
        """测试更新任务为空标题"""
        task = task_manager.add_task("原始任务")
        
        with pytest.raises(ValueError, match="任务标题不能为空"):
            task_manager.update_task(task.id, title="")
    
    # 第4轮TDD：任务删除
    def test_delete_task(self, task_manager):
        """测试删除任务"""
        task = task_manager.add_task("待删除任务")
        
        success = task_manager.delete_task(task.id)
        assert success is True
        
        # 验证任务已被删除
        assert task_manager.get_task(task.id) is None
        assert len(task_manager.get_all_tasks()) == 0
    
    def test_delete_nonexistent_task(self, task_manager):
        """测试删除不存在的任务"""
        success = task_manager.delete_task(999)
        assert success is False
    
    # 第5轮TDD：任务状态管理
    def test_complete_task(self, task_manager):
        """测试完成任务"""
        task = task_manager.add_task("待完成任务")
        
        completed_task = task_manager.complete_task(task.id)
        
        assert completed_task.status == TaskStatus.COMPLETED
        assert completed_task.completed_at is not None
        assert isinstance(completed_task.completed_at, datetime)
    
    def test_complete_already_completed_task(self, task_manager):
        """测试完成已完成的任务"""
        task = task_manager.add_task("任务")
        task_manager.complete_task(task.id)
        
        with pytest.raises(ValueError, match="任务已经完成"):
            task_manager.complete_task(task.id)
    
    def test_start_task(self, task_manager):
        """测试开始任务"""
        task = task_manager.add_task("待开始任务")
        
        started_task = task_manager.start_task(task.id)
        
        assert started_task.status == TaskStatus.IN_PROGRESS
    
    def test_cancel_task(self, task_manager):
        """测试取消任务"""
        task = task_manager.add_task("待取消任务")
        
        cancelled_task = task_manager.cancel_task(task.id)
        
        assert cancelled_task.status == TaskStatus.CANCELLED
    
    def test_cancel_completed_task(self, task_manager):
        """测试取消已完成的任务"""
        task = task_manager.add_task("任务")
        task_manager.complete_task(task.id)
        
        with pytest.raises(ValueError, match="已完成的任务不能取消"):
            task_manager.cancel_task(task.id)
    
    # 第6轮TDD：任务查询和过滤
    def test_get_tasks_by_status(self, task_manager):
        """测试根据状态获取任务"""
        task1 = task_manager.add_task("任务1")
        task2 = task_manager.add_task("任务2")
        task3 = task_manager.add_task("任务3")
        
        task_manager.complete_task(task1.id)
        task_manager.start_task(task2.id)
        # task3保持PENDING状态
        
        completed_tasks = task_manager.get_tasks_by_status(TaskStatus.COMPLETED)
        in_progress_tasks = task_manager.get_tasks_by_status(TaskStatus.IN_PROGRESS)
        pending_tasks = task_manager.get_tasks_by_status(TaskStatus.PENDING)
        
        assert len(completed_tasks) == 1
        assert len(in_progress_tasks) == 1
        assert len(pending_tasks) == 1
        
        assert completed_tasks[0].id == task1.id
        assert in_progress_tasks[0].id == task2.id
        assert pending_tasks[0].id == task3.id
    
    def test_get_tasks_by_priority(self, task_manager):
        """测试根据优先级获取任务"""
        task_manager.add_task("低优先级", priority=Priority.LOW)
        task_manager.add_task("中优先级", priority=Priority.MEDIUM)
        task_manager.add_task("高优先级", priority=Priority.HIGH)
        task_manager.add_task("紧急", priority=Priority.URGENT)
        
        high_priority_tasks = task_manager.get_tasks_by_priority(Priority.HIGH)
        urgent_tasks = task_manager.get_tasks_by_priority(Priority.URGENT)
        
        assert len(high_priority_tasks) == 1
        assert len(urgent_tasks) == 1
        assert high_priority_tasks[0].title == "高优先级"
        assert urgent_tasks[0].title == "紧急"
    
    # 第7轮TDD：过期任务检查
    def test_task_is_overdue(self, task_manager):
        """测试任务过期检查"""
        # 创建过期任务
        past_date = datetime.now() - timedelta(days=1)
        overdue_task = task_manager.add_task("过期任务", due_date=past_date)
        
        # 创建未过期任务
        future_date = datetime.now() + timedelta(days=1)
        future_task = task_manager.add_task("未来任务", due_date=future_date)
        
        # 创建无截止日期任务
        no_due_task = task_manager.add_task("无截止日期任务")
        
        assert overdue_task.is_overdue() is True
        assert future_task.is_overdue() is False
        assert no_due_task.is_overdue() is False
    
    def test_completed_task_not_overdue(self, task_manager):
        """测试已完成任务不算过期"""
        past_date = datetime.now() - timedelta(days=1)
        task = task_manager.add_task("过期但已完成", due_date=past_date)
        task_manager.complete_task(task.id)
        
        assert task.is_overdue() is False
    
    def test_get_overdue_tasks(self, task_manager):
        """测试获取过期任务"""
        # 创建过期任务
        past_date = datetime.now() - timedelta(days=1)
        task_manager.add_task("过期任务1", due_date=past_date)
        task_manager.add_task("过期任务2", due_date=past_date)
        
        # 创建未过期任务
        future_date = datetime.now() + timedelta(days=1)
        task_manager.add_task("未来任务", due_date=future_date)
        
        overdue_tasks = task_manager.get_overdue_tasks()
        assert len(overdue_tasks) == 2
    
    # 第8轮TDD：任务搜索
    def test_search_tasks_by_title(self, task_manager):
        """测试按标题搜索任务"""
        task_manager.add_task("学习Python")
        task_manager.add_task("学习Java")
        task_manager.add_task("写代码")
        
        results = task_manager.search_tasks("学习")
        assert len(results) == 2
        
        titles = [task.title for task in results]
        assert "学习Python" in titles
        assert "学习Java" in titles
    
    def test_search_tasks_by_description(self, task_manager):
        """测试按描述搜索任务"""
        task_manager.add_task("任务1", description="完成Python项目")
        task_manager.add_task("任务2", description="学习数据库")
        
        results = task_manager.search_tasks("Python")
        assert len(results) == 1
        assert results[0].title == "任务1"
    
    def test_search_tasks_by_tags(self, task_manager):
        """测试按标签搜索任务"""
        task_manager.add_task("任务1", tags=["Python", "编程"])
        task_manager.add_task("任务2", tags=["Java", "编程"])
        task_manager.add_task("任务3", tags=["设计"])
        
        results = task_manager.search_tasks("编程")
        assert len(results) == 2
        
        results = task_manager.search_tasks("Python")
        assert len(results) == 1
        assert results[0].title == "任务1"
    
    def test_search_tasks_empty_keyword(self, task_manager):
        """测试空关键词搜索"""
        task_manager.add_task("任务1")
        
        results = task_manager.search_tasks("")
        assert len(results) == 0
        
        results = task_manager.search_tasks("   ")
        assert len(results) == 0
    
    def test_get_tasks_by_tag(self, task_manager):
        """测试根据标签获取任务"""
        task_manager.add_task("任务1", tags=["工作", "重要"])
        task_manager.add_task("任务2", tags=["个人", "重要"])
        task_manager.add_task("任务3", tags=["工作"])
        
        work_tasks = task_manager.get_tasks_by_tag("工作")
        important_tasks = task_manager.get_tasks_by_tag("重要")
        
        assert len(work_tasks) == 2
        assert len(important_tasks) == 2
    
    # 第9轮TDD：统计功能
    def test_get_statistics_empty(self, task_manager):
        """测试空任务管理器的统计"""
        stats = task_manager.get_statistics()
        
        assert stats['total_tasks'] == 0
        assert stats['completed_tasks'] == 0
        assert stats['completion_rate'] == 0.0
    
    def test_get_statistics_with_tasks(self, task_manager):
        """测试有任务时的统计"""
        # 创建不同状态的任务
        task1 = task_manager.add_task("任务1")
        task2 = task_manager.add_task("任务2")
        task3 = task_manager.add_task("任务3")
        task4 = task_manager.add_task("任务4")
        
        task_manager.complete_task(task1.id)
        task_manager.complete_task(task2.id)
        task_manager.start_task(task3.id)
        task_manager.cancel_task(task4.id)
        
        stats = task_manager.get_statistics()
        
        assert stats['total_tasks'] == 4
        assert stats['completed_tasks'] == 2
        assert stats['pending_tasks'] == 0
        assert stats['in_progress_tasks'] == 1
        assert stats['cancelled_tasks'] == 1
        assert stats['completion_rate'] == 50.0
    
    def test_get_statistics_with_overdue_tasks(self, task_manager):
        """测试包含过期任务的统计"""
        past_date = datetime.now() - timedelta(days=1)
        task_manager.add_task("过期任务", due_date=past_date)
        task_manager.add_task("正常任务")
        
        stats = task_manager.get_statistics()
        
        assert stats['total_tasks'] == 2
        assert stats['overdue_tasks'] == 1
    
    # 第10轮TDD：任务转换为字典
    def test_task_to_dict(self, task_manager, sample_task_data):
        """测试任务转换为字典"""
        task = task_manager.add_task(**sample_task_data)
        task_dict = task.to_dict()
        
        assert task_dict['id'] == task.id
        assert task_dict['title'] == task.title
        assert task_dict['description'] == task.description
        assert task_dict['priority'] == task.priority.value
        assert task_dict['status'] == task.status.value
        assert task_dict['tags'] == task.tags
        assert 'created_at' in task_dict
        assert 'due_date' in task_dict
        assert 'completed_at' in task_dict
    
    def test_completed_task_to_dict(self, task_manager):
        """测试已完成任务转换为字典"""
        task = task_manager.add_task("测试任务")
        task_manager.complete_task(task.id)
        
        task_dict = task.to_dict()
        
        assert task_dict['status'] == TaskStatus.COMPLETED.value
        assert task_dict['completed_at'] is not None


# 集成测试
class TestTaskManagerIntegration:
    """任务管理器集成测试"""
    
    @pytest.fixture
    def task_manager(self):
        """任务管理器fixture"""
        return TaskManager()
    
    def test_complete_workflow(self, task_manager):
        """测试完整工作流程"""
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
    
    def test_multiple_tasks_workflow(self, task_manager):
        """测试多任务工作流程"""
        # 创建多个任务
        tasks_data = [
            ("学习Python", Priority.HIGH, ["学习", "Python"]),
            ("写文档", Priority.MEDIUM, ["文档"]),
            ("代码审查", Priority.LOW, ["审查", "代码"]),
            ("部署应用", Priority.URGENT, ["部署"])
        ]
        
        created_tasks = []
        for title, priority, tags in tasks_data:
            task = task_manager.add_task(title, priority=priority, tags=tags)
            created_tasks.append(task)
        
        # 完成一些任务
        task_manager.complete_task(created_tasks[0].id)
        task_manager.start_task(created_tasks[1].id)
        task_manager.cancel_task(created_tasks[2].id)
        
        # 验证状态
        assert len(task_manager.get_tasks_by_status(TaskStatus.COMPLETED)) == 1
        assert len(task_manager.get_tasks_by_status(TaskStatus.IN_PROGRESS)) == 1
        assert len(task_manager.get_tasks_by_status(TaskStatus.CANCELLED)) == 1
        assert len(task_manager.get_tasks_by_status(TaskStatus.PENDING)) == 1
        
        # 验证搜索
        python_tasks = task_manager.search_tasks("Python")
        assert len(python_tasks) == 1
        
        # 验证标签查询
        learning_tasks = task_manager.get_tasks_by_tag("学习")
        assert len(learning_tasks) == 1
        
        # 验证优先级查询
        urgent_tasks = task_manager.get_tasks_by_priority(Priority.URGENT)
        assert len(urgent_tasks) == 1
        assert urgent_tasks[0].title == "部署应用"


if __name__ == "__main__":
    # 运行测试
    pytest.main([__file__, "-v", "--tb=short"])