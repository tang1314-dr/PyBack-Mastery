"""
任务管理器

实现任务的CRUD操作和各种查询功能
"""

from typing import Dict, List, Optional
from datetime import datetime

from .models import Task, TaskStatus, Priority
from .exceptions import TaskNotFoundError, InvalidTaskDataError, TaskStatusError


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
            raise InvalidTaskDataError("任务标题不能为空")
        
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
            raise TaskNotFoundError(f"任务 {task_id} 不存在")
        
        if title is not None:
            if not title.strip():
                raise InvalidTaskDataError("任务标题不能为空")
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
            raise TaskNotFoundError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise TaskStatusError("任务已经完成")
        
        task.status = TaskStatus.COMPLETED
        task.completed_at = datetime.now()
        return task
    
    def start_task(self, task_id: int) -> Task:
        """开始任务"""
        task = self.get_task(task_id)
        if not task:
            raise TaskNotFoundError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise TaskStatusError("已完成的任务不能重新开始")
        
        task.status = TaskStatus.IN_PROGRESS
        return task
    
    def cancel_task(self, task_id: int) -> Task:
        """取消任务"""
        task = self.get_task(task_id)
        if not task:
            raise TaskNotFoundError(f"任务 {task_id} 不存在")
        
        if task.status == TaskStatus.COMPLETED:
            raise TaskStatusError("已完成的任务不能取消")
        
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
    
    def get_statistics(self) -> Dict[str, any]:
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