#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例1：枚举类型的使用

这个程序展示如何使用Python的Enum类来定义常量和状态
学习目标：
- 理解枚举类型的概念和优势
- 学会定义和使用枚举
- 掌握枚举的比较和遍历
"""

from enum import Enum, auto

print("=== 枚举类型使用示例 ===\n")

# 1. 基本枚举定义
class Color(Enum):
    """颜色枚举"""
    RED = "红色"
    GREEN = "绿色"
    BLUE = "蓝色"
    YELLOW = "黄色"

class Priority(Enum):
    """优先级枚举 - 使用数字值"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    URGENT = 4

class Status(Enum):
    """状态枚举 - 使用auto()自动分配值"""
    PENDING = auto()
    PROCESSING = auto()
    COMPLETED = auto()
    FAILED = auto()

# 2. 枚举的基本使用
print("1. 枚举的基本使用：")
print(f"红色：{Color.RED}")
print(f"红色的值：{Color.RED.value}")
print(f"红色的名称：{Color.RED.name}")
print()

# 3. 枚举比较
print("2. 枚举比较：")
current_priority = Priority.HIGH
print(f"当前优先级：{current_priority}")
print(f"是否为高优先级：{current_priority == Priority.HIGH}")
print(f"是否为紧急：{current_priority == Priority.URGENT}")
print(f"优先级数值比较：{current_priority.value > Priority.MEDIUM.value}")
print()

# 4. 遍历枚举
print("3. 遍历所有颜色：")
for color in Color:
    print(f"  {color.name}: {color.value}")
print()

print("4. 遍历所有状态：")
for status in Status:
    print(f"  {status.name}: {status.value}")
print()

# 5. 实际应用示例：任务管理
class TaskStatus(Enum):
    """任务状态"""
    TODO = "待办"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"
    CANCELLED = "已取消"

class Task:
    """简单的任务类"""
    def __init__(self, title, priority=Priority.MEDIUM):
        self.title = title
        self.priority = priority
        self.status = TaskStatus.TODO
    
    def start_task(self):
        """开始任务"""
        if self.status == TaskStatus.TODO:
            self.status = TaskStatus.IN_PROGRESS
            print(f"✅ 任务 '{self.title}' 已开始")
        else:
            print(f"❌ 任务 '{self.title}' 无法开始，当前状态：{self.status.value}")
    
    def complete_task(self):
        """完成任务"""
        if self.status == TaskStatus.IN_PROGRESS:
            self.status = TaskStatus.COMPLETED
            print(f"🎉 任务 '{self.title}' 已完成")
        else:
            print(f"❌ 任务 '{self.title}' 无法完成，当前状态：{self.status.value}")
    
    def get_priority_level(self):
        """获取优先级描述"""
        if self.priority == Priority.URGENT:
            return "🔴 紧急"
        elif self.priority == Priority.HIGH:
            return "🟠 高"
        elif self.priority == Priority.MEDIUM:
            return "🟡 中"
        else:
            return "🟢 低"
    
    def __str__(self):
        return f"[{self.status.value}] {self.title} - {self.get_priority_level()}"

# 6. 实际使用示例
print("5. 任务管理示例：")
tasks = [
    Task("完成项目报告", Priority.HIGH),
    Task("回复邮件", Priority.LOW),
    Task("参加会议", Priority.URGENT),
    Task("代码审查", Priority.MEDIUM)
]

print("初始任务列表：")
for task in tasks:
    print(f"  {task}")
print()

# 开始一些任务
print("开始执行任务：")
tasks[0].start_task()  # 完成项目报告
tasks[2].start_task()  # 参加会议
print()

# 完成一些任务
print("完成任务：")
tasks[2].complete_task()  # 参加会议
print()

print("更新后的任务列表：")
for task in tasks:
    print(f"  {task}")
print()

# 7. 枚举的高级用法：按优先级排序
print("6. 按优先级排序任务：")
sorted_tasks = sorted(tasks, key=lambda t: t.priority.value, reverse=True)
for task in sorted_tasks:
    print(f"  {task}")

print("\n=== 枚举示例完成 ===")