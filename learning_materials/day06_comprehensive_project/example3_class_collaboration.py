#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例3：类的协作关系

这个程序展示如何设计多个类之间的协作关系，实现复杂的业务逻辑
学习目标：
- 理解类之间的协作关系
- 学会设计类的接口和交互
- 掌握组合和聚合的概念
- 实践面向对象设计原则
"""

from datetime import datetime
from enum import Enum
import uuid

print("=== 类的协作关系示例 ===\n")

# 1. 定义枚举和基础类
class ProjectStatus(Enum):
    """项目状态"""
    PLANNING = "规划中"
    ACTIVE = "进行中"
    ON_HOLD = "暂停"
    COMPLETED = "已完成"
    CANCELLED = "已取消"

class TaskPriority(Enum):
    """任务优先级"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4

class TaskStatus(Enum):
    """任务状态"""
    TODO = "待办"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"

# 2. 用户类
class User:
    """用户类 - 表示项目成员"""
    def __init__(self, name, email, role="成员"):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.email = email
        self.role = role
        self.assigned_tasks = []  # 分配给用户的任务列表
    
    def assign_task(self, task):
        """分配任务给用户"""
        if task not in self.assigned_tasks:
            self.assigned_tasks.append(task)
            task.assignee = self
            print(f"📋 任务 '{task.title}' 已分配给 {self.name}")
    
    def complete_task(self, task):
        """完成任务"""
        if task in self.assigned_tasks and task.status != TaskStatus.COMPLETED:
            task.mark_completed()
            print(f"🎉 {self.name} 完成了任务：{task.title}")
    
    def get_active_tasks(self):
        """获取活跃任务"""
        return [task for task in self.assigned_tasks 
                if task.status in [TaskStatus.TODO, TaskStatus.IN_PROGRESS]]
    
    def get_workload(self):
        """获取工作负载"""
        active_tasks = self.get_active_tasks()
        total_priority = sum(task.priority.value for task in active_tasks)
        return len(active_tasks), total_priority
    
    def __str__(self):
        active_count, priority_sum = self.get_workload()
        return f"{self.name} ({self.role}) - {active_count} 个活跃任务"

# 3. 任务类
class Task:
    """任务类 - 表示单个任务"""
    def __init__(self, title, description="", priority=TaskPriority.MEDIUM):
        self.id = str(uuid.uuid4())[:8]
        self.title = title
        self.description = description
        self.priority = priority
        self.status = TaskStatus.TODO
        self.assignee = None  # 分配的用户
        self.project = None   # 所属项目
        self.created_at = datetime.now()
        self.completed_at = None
        self.dependencies = []  # 依赖的任务
    
    def add_dependency(self, task):
        """添加依赖任务"""
        if task not in self.dependencies:
            self.dependencies.append(task)
            print(f"🔗 任务 '{self.title}' 依赖于 '{task.title}'")
    
    def can_start(self):
        """检查是否可以开始（所有依赖任务都已完成）"""
        return all(dep.status == TaskStatus.COMPLETED for dep in self.dependencies)
    
    def start(self):
        """开始任务"""
        if not self.can_start():
            pending_deps = [dep.title for dep in self.dependencies 
                          if dep.status != TaskStatus.COMPLETED]
            print(f"❌ 任务 '{self.title}' 无法开始，等待依赖任务：{', '.join(pending_deps)}")
            return False
        
        if self.status == TaskStatus.TODO:
            self.status = TaskStatus.IN_PROGRESS
            print(f"🚀 任务 '{self.title}' 已开始")
            return True
        return False
    
    def mark_completed(self):
        """标记为已完成"""
        if self.status != TaskStatus.COMPLETED:
            self.status = TaskStatus.COMPLETED
            self.completed_at = datetime.now()
            # 通知项目更新进度
            if self.project:
                self.project.update_progress()
    
    def get_priority_icon(self):
        """获取优先级图标"""
        icons = {
            TaskPriority.URGENT: "🔴",
            TaskPriority.HIGH: "🟠",
            TaskPriority.MEDIUM: "🟡",
            TaskPriority.LOW: "🟢"
        }
        return icons.get(self.priority, "⚪")
    
    def __str__(self):
        assignee_info = f" -> {self.assignee.name}" if self.assignee else " (未分配)"
        return f"[{self.status.value}] {self.title} {self.get_priority_icon()}{assignee_info}"

# 4. 项目类
class Project:
    """项目类 - 管理多个任务和用户"""
    def __init__(self, name, description=""):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.description = description
        self.status = ProjectStatus.PLANNING
        self.created_at = datetime.now()
        self.tasks = []       # 项目任务列表
        self.members = []     # 项目成员列表
        self.manager = None   # 项目经理
    
    def add_member(self, user):
        """添加项目成员"""
        if user not in self.members:
            self.members.append(user)
            print(f"👥 {user.name} 加入项目：{self.name}")
    
    def set_manager(self, user):
        """设置项目经理"""
        self.manager = user
        if user not in self.members:
            self.add_member(user)
        print(f"👨‍💼 {user.name} 成为项目经理")
    
    def add_task(self, task):
        """添加任务到项目"""
        if task not in self.tasks:
            self.tasks.append(task)
            task.project = self
            print(f"📝 任务 '{task.title}' 添加到项目：{self.name}")
    
    def assign_task(self, task, user):
        """分配任务给用户"""
        if task in self.tasks and user in self.members:
            user.assign_task(task)
        else:
            print(f"❌ 无法分配任务：任务或用户不在项目中")
    
    def start_project(self):
        """启动项目"""
        if self.status == ProjectStatus.PLANNING:
            self.status = ProjectStatus.ACTIVE
            print(f"🚀 项目 '{self.name}' 已启动")
    
    def update_progress(self):
        """更新项目进度"""
        if not self.tasks:
            return
        
        completed_tasks = [task for task in self.tasks if task.status == TaskStatus.COMPLETED]
        progress = len(completed_tasks) / len(self.tasks) * 100
        
        print(f"📊 项目 '{self.name}' 进度：{progress:.1f}% ({len(completed_tasks)}/{len(self.tasks)})")
        
        # 如果所有任务完成，项目完成
        if progress == 100 and self.status == ProjectStatus.ACTIVE:
            self.status = ProjectStatus.COMPLETED
            print(f"🎉 项目 '{self.name}' 已完成！")
    
    def get_task_distribution(self):
        """获取任务分配情况"""
        distribution = {}
        for member in self.members:
            active_tasks = member.get_active_tasks()
            distribution[member.name] = len(active_tasks)
        return distribution
    
    def get_project_summary(self):
        """获取项目摘要"""
        total_tasks = len(self.tasks)
        completed_tasks = len([t for t in self.tasks if t.status == TaskStatus.COMPLETED])
        in_progress_tasks = len([t for t in self.tasks if t.status == TaskStatus.IN_PROGRESS])
        
        return {
            'total_tasks': total_tasks,
            'completed': completed_tasks,
            'in_progress': in_progress_tasks,
            'todo': total_tasks - completed_tasks - in_progress_tasks,
            'progress': (completed_tasks / total_tasks * 100) if total_tasks > 0 else 0
        }
    
    def __str__(self):
        summary = self.get_project_summary()
        return f"项目：{self.name} [{self.status.value}] - 进度：{summary['progress']:.1f}%"

# 5. 实际使用示例
print("1. 创建项目和用户：")
# 创建项目
web_project = Project("电商网站开发", "开发一个现代化的电商网站")

# 创建用户
alice = User("Alice", "alice@example.com", "前端开发")
bob = User("Bob", "bob@example.com", "后端开发")
charlie = User("Charlie", "charlie@example.com", "项目经理")

# 设置项目结构
web_project.set_manager(charlie)
web_project.add_member(alice)
web_project.add_member(bob)
print()

print("2. 创建任务：")
# 创建任务
task1 = Task("设计数据库结构", "设计用户、商品、订单等表结构", TaskPriority.HIGH)
task2 = Task("实现用户认证", "实现用户注册、登录功能", TaskPriority.HIGH)
task3 = Task("开发商品管理", "实现商品的增删改查功能", TaskPriority.MEDIUM)
task4 = Task("设计前端界面", "设计用户界面和交互", TaskPriority.MEDIUM)
task5 = Task("集成测试", "进行系统集成测试", TaskPriority.HIGH)

# 设置任务依赖关系
task2.add_dependency(task1)  # 用户认证依赖数据库结构
task3.add_dependency(task1)  # 商品管理依赖数据库结构
task5.add_dependency(task2)  # 集成测试依赖用户认证
task5.add_dependency(task3)  # 集成测试依赖商品管理
task5.add_dependency(task4)  # 集成测试依赖前端界面

# 添加任务到项目
for task in [task1, task2, task3, task4, task5]:
    web_project.add_task(task)
print()

print("3. 分配任务：")
web_project.assign_task(task1, bob)    # 数据库结构 -> Bob
web_project.assign_task(task2, bob)    # 用户认证 -> Bob
web_project.assign_task(task3, bob)    # 商品管理 -> Bob
web_project.assign_task(task4, alice)  # 前端界面 -> Alice
web_project.assign_task(task5, charlie) # 集成测试 -> Charlie
print()

print("4. 启动项目：")
web_project.start_project()
print()

print("5. 执行任务：")
print("当前任务状态：")
for task in web_project.tasks:
    print(f"  {task}")
print()

# 开始执行任务
print("开始执行任务：")
task1.start()  # 可以开始，没有依赖
task2.start()  # 无法开始，依赖task1
task4.start()  # 可以开始，没有依赖
print()

# 完成一些任务
print("完成任务：")
bob.complete_task(task1)   # Bob完成数据库设计
print()

# 现在可以开始依赖任务了
print("开始依赖任务：")
task2.start()  # 现在可以开始了
task3.start()  # 现在可以开始了
print()

# 继续完成任务
alice.complete_task(task4)  # Alice完成前端界面
bob.complete_task(task2)    # Bob完成用户认证
bob.complete_task(task3)    # Bob完成商品管理
print()

# 最后的集成测试
task5.start()  # 现在可以开始集成测试了
charlie.complete_task(task5)  # Charlie完成集成测试
print()

print("6. 项目总结：")
print(f"项目状态：{web_project}")
print("\n任务分配情况：")
distribution = web_project.get_task_distribution()
for member, task_count in distribution.items():
    print(f"  {member}: {task_count} 个活跃任务")

print("\n团队成员工作情况：")
for member in web_project.members:
    print(f"  {member}")

print("\n最终任务状态：")
for task in web_project.tasks:
    print(f"  {task}")

print("\n=== 类协作关系示例完成 ===")