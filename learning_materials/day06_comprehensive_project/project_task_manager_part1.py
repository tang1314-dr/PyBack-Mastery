#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第6天项目：个人任务管理系统（第一部分）

项目功能：
1. 任务的增删改查
2. 任务分类和优先级管理
3. 任务状态跟踪
4. 基础的搜索和过滤功能

学习目标：
- 综合运用前面学到的所有知识
- 学习项目架构设计
- 实践面向对象编程
- 理解类之间的协作关系
"""

from datetime import datetime, timedelta
from enum import Enum
import uuid

print("=== 第6天项目：个人任务管理系统（第一部分） ===\n")

# 1. 枚举定义
class Priority(Enum):
    """任务优先级枚举"""
    LOW = "低"
    MEDIUM = "中"
    HIGH = "高"

class Status(Enum):
    """任务状态枚举"""
    TODO = "待办"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"
    CANCELLED = "已取消"

# 2. 任务类
class Task:
    """任务类 - 表示单个任务"""
    
    def __init__(self, title, description="", category="默认", 
                 priority=Priority.MEDIUM, due_date=None):
        """初始化任务"""
        self.id = self._generate_id()
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = Status.TODO
        self.created_date = datetime.now()
        self.due_date = due_date
        self.completed_date = None
        self.tags = []  # 标签列表
        
        print(f"✅ 任务创建成功：{title} (ID: {self.id})")
    
    def _generate_id(self):
        """生成唯一ID"""
        return str(uuid.uuid4())[:8]
    
    def __str__(self):
        """字符串表示"""
        status_icon = self._get_status_icon()
        priority_icon = self._get_priority_icon()
        due_info = self._get_due_info()
        
        return f"{status_icon} [{self.id}] {self.title} {priority_icon} {due_info}"
    
    def __repr__(self):
        """开发者友好的表示"""
        return f"Task('{self.title}', category='{self.category}', priority={self.priority.name})"
    
    def _get_status_icon(self):
        """获取状态图标"""
        icons = {
            Status.TODO: "⭕",
            Status.IN_PROGRESS: "🔄",
            Status.COMPLETED: "✅",
            Status.CANCELLED: "❌"
        }
        return icons.get(self.status, "❓")
    
    def _get_priority_icon(self):
        """获取优先级图标"""
        icons = {
            Priority.HIGH: "🔴",
            Priority.MEDIUM: "🟡",
            Priority.LOW: "🟢"
        }
        return icons.get(self.priority, "⚪")
    
    def _get_due_info(self):
        """获取截止日期信息"""
        if not self.due_date:
            return ""
        
        now = datetime.now()
        if self.due_date < now and self.status != Status.COMPLETED:
            days_overdue = (now - self.due_date).days
            return f"⚠️ 逾期{days_overdue}天"
        elif self.due_date.date() == now.date():
            return "📅 今天到期"
        else:
            days_left = (self.due_date - now).days
            if days_left <= 3:
                return f"⏰ {days_left}天后到期"
            else:
                return f"📅 {self.due_date.strftime('%m-%d')}"
    
    def mark_completed(self):
        """标记为已完成"""
        if self.status != Status.COMPLETED:
            self.status = Status.COMPLETED
            self.completed_date = datetime.now()
            print(f"🎉 任务已完成：{self.title}")
            return True
        return False
    
    def mark_in_progress(self):
        """标记为进行中"""
        if self.status == Status.TODO:
            self.status = Status.IN_PROGRESS
            print(f"🔄 任务开始进行：{self.title}")
            return True
        return False
    
    def mark_cancelled(self):
        """标记为已取消"""
        if self.status not in [Status.COMPLETED, Status.CANCELLED]:
            self.status = Status.CANCELLED
            print(f"❌ 任务已取消：{self.title}")
            return True
        return False
    
    def add_tag(self, tag):
        """添加标签"""
        if tag not in self.tags:
            self.tags.append(tag)
            print(f"🏷️ 添加标签：{tag}")
    
    def remove_tag(self, tag):
        """移除标签"""
        if tag in self.tags:
            self.tags.remove(tag)
            print(f"🗑️ 移除标签：{tag}")
    
    def is_overdue(self):
        """检查是否过期"""
        if self.due_date and self.status not in [Status.COMPLETED, Status.CANCELLED]:
            return datetime.now() > self.due_date
        return False
    
    def get_age_days(self):
        """获取任务创建天数"""
        return (datetime.now() - self.created_date).days
    
    def get_detailed_info(self):
        """获取详细信息"""
        info = f"""
📋 任务详情
{'='*40}
ID: {self.id}
标题: {self.title}
描述: {self.description or '无'}
分类: {self.category}
优先级: {self.priority.value}
状态: {self.status.value}
创建时间: {self.created_date.strftime('%Y-%m-%d %H:%M')}
截止时间: {self.due_date.strftime('%Y-%m-%d %H:%M') if self.due_date else '无'}
完成时间: {self.completed_date.strftime('%Y-%m-%d %H:%M') if self.completed_date else '未完成'}
标签: {', '.join(self.tags) if self.tags else '无'}
创建天数: {self.get_age_days()} 天
{'='*40}
"""
        return info

# 3. 任务管理器类
class TaskManager:
    """任务管理器类 - 管理所有任务"""
    
    def __init__(self):
        """初始化任务管理器"""
        self.tasks = []
        self.categories = {'默认', '工作', '学习', '生活', '健康', '购物', '娱乐'}
        self.next_id = 1
        print("🚀 任务管理系统启动")
    
    def add_task(self, title, description="", category="默认", 
                 priority=Priority.MEDIUM, due_date=None):
        """添加新任务"""
        if not title.strip():
            print("❌ 任务标题不能为空")
            return None
        
        task = Task(title, description, category, priority, due_date)
        self.tasks.append(task)
        self.categories.add(category)
        
        return task
    
    def remove_task(self, task_id):
        """删除任务"""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            print(f"🗑️ 任务已删除：{task.title}")
            return True
        else:
            print(f"❌ 未找到ID为 {task_id} 的任务")
            return False
    
    def get_task(self, task_id):
        """根据ID获取任务"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id, **kwargs):
        """更新任务信息"""
        task = self.get_task(task_id)
        if not task:
            print(f"❌ 未找到ID为 {task_id} 的任务")
            return False
        
        updated_fields = []
        for key, value in kwargs.items():
            if hasattr(task, key):
                old_value = getattr(task, key)
                setattr(task, key, value)
                updated_fields.append(f"{key}: {old_value} → {value}")
        
        if updated_fields:
            print(f"✏️ 任务已更新：{task.title}")
            for field in updated_fields:
                print(f"   {field}")
            return True
        return False
    
    def list_tasks(self, filter_func=None, sort_key=None, reverse=False):
        """列出任务"""
        tasks = self.tasks
        
        # 应用过滤器
        if filter_func:
            tasks = [task for task in tasks if filter_func(task)]
        
        # 排序
        if sort_key:
            tasks.sort(key=sort_key, reverse=reverse)
        
        return tasks
    
    def get_tasks_by_category(self, category):
        """按分类获取任务"""
        return [task for task in self.tasks if task.category == category]
    
    def get_tasks_by_status(self, status):
        """按状态获取任务"""
        return [task for task in self.tasks if task.status == status]
    
    def get_tasks_by_priority(self, priority):
        """按优先级获取任务"""
        return [task for task in self.tasks if task.priority == priority]
    
    def search_tasks(self, keyword):
        """搜索任务"""
        if not keyword:
            return []
        
        keyword = keyword.lower()
        results = []
        
        for task in self.tasks:
            # 在标题、描述、分类、标签中搜索
            if (keyword in task.title.lower() or 
                keyword in task.description.lower() or
                keyword in task.category.lower() or
                any(keyword in tag.lower() for tag in task.tags)):
                results.append(task)
        
        return results
    
    def get_overdue_tasks(self):
        """获取过期任务"""
        return [task for task in self.tasks if task.is_overdue()]
    
    def get_today_tasks(self):
        """获取今天到期的任务"""
        today = datetime.now().date()
        return [task for task in self.tasks 
                if task.due_date and task.due_date.date() == today 
                and task.status != Status.COMPLETED]
    
    def get_upcoming_tasks(self, days=7):
        """获取即将到期的任务"""
        now = datetime.now()
        future = now + timedelta(days=days)
        
        return [task for task in self.tasks 
                if task.due_date and now <= task.due_date <= future 
                and task.status != Status.COMPLETED]
    
    def get_statistics(self):
        """获取统计信息"""
        total = len(self.tasks)
        if total == 0:
            return {
                'total': 0,
                'completed': 0,
                'in_progress': 0,
                'todo': 0,
                'cancelled': 0,
                'overdue': 0,
                'completion_rate': 0
            }
        
        completed = len([t for t in self.tasks if t.status == Status.COMPLETED])
        in_progress = len([t for t in self.tasks if t.status == Status.IN_PROGRESS])
        todo = len([t for t in self.tasks if t.status == Status.TODO])
        cancelled = len([t for t in self.tasks if t.status == Status.CANCELLED])
        overdue = len(self.get_overdue_tasks())
        
        return {
            'total': total,
            'completed': completed,
            'in_progress': in_progress,
            'todo': todo,
            'cancelled': cancelled,
            'overdue': overdue,
            'completion_rate': round(completed / total * 100, 1)
        }
    
    def print_statistics(self):
        """打印统计信息"""
        stats = self.get_statistics()
        
        print(f"\n📊 任务统计")
        print("=" * 30)
        print(f"总任务数: {stats['total']}")
        print(f"已完成: {stats['completed']} ✅")
        print(f"进行中: {stats['in_progress']} 🔄")
        print(f"待办: {stats['todo']} ⭕")
        print(f"已取消: {stats['cancelled']} ❌")
        print(f"过期: {stats['overdue']} ⚠️")
        print(f"完成率: {stats['completion_rate']}%")
        print("=" * 30)
    
    def print_tasks(self, tasks=None, title="任务列表"):
        """打印任务列表"""
        if tasks is None:
            tasks = self.tasks
        
        if not tasks:
            print(f"\n📝 {title}: 暂无任务")
            return
        
        print(f"\n📝 {title} ({len(tasks)} 个任务)")
        print("-" * 60)
        
        for i, task in enumerate(tasks, 1):
            print(f"{i:2d}. {task}")
        
        print("-" * 60)

# 4. 演示程序
def demo_task_manager():
    """演示任务管理系统功能"""
    
    # 创建任务管理器
    manager = TaskManager()
    
    print("\n1. 添加任务演示：")
    # 添加一些示例任务
    task1 = manager.add_task(
        "完成Python学习", 
        "学习Python面向对象编程", 
        "学习", 
        Priority.HIGH,
        datetime.now() + timedelta(days=3)
    )
    
    task2 = manager.add_task(
        "买菜做饭", 
        "去超市买菜，准备晚餐", 
        "生活", 
        Priority.MEDIUM,
        datetime.now() + timedelta(hours=2)
    )
    
    task3 = manager.add_task(
        "健身锻炼", 
        "去健身房锻炼1小时", 
        "健康", 
        Priority.LOW,
        datetime.now() + timedelta(days=1)
    )
    
    task4 = manager.add_task(
        "项目会议", 
        "参加项目进度讨论会议", 
        "工作", 
        Priority.HIGH,
        datetime.now() - timedelta(days=1)  # 过期任务
    )
    
    task5 = manager.add_task(
        "读书", 
        "阅读《Python编程》第5章", 
        "学习", 
        Priority.MEDIUM
    )
    
    print("\n2. 任务列表：")
    manager.print_tasks()
    
    print("\n3. 任务操作演示：")
    # 标记任务状态
    task1.mark_in_progress()
    task2.mark_completed()
    task4.mark_cancelled()
    
    # 添加标签
    task1.add_tag("重要")
    task1.add_tag("编程")
    task3.add_tag("运动")
    
    print("\n4. 更新后的任务列表：")
    manager.print_tasks()
    
    print("\n5. 按分类查看任务：")
    learning_tasks = manager.get_tasks_by_category("学习")
    manager.print_tasks(learning_tasks, "学习类任务")
    
    print("\n6. 按状态查看任务：")
    todo_tasks = manager.get_tasks_by_status(Status.TODO)
    manager.print_tasks(todo_tasks, "待办任务")
    
    print("\n7. 按优先级查看任务：")
    high_priority_tasks = manager.get_tasks_by_priority(Priority.HIGH)
    manager.print_tasks(high_priority_tasks, "高优先级任务")
    
    print("\n8. 搜索功能演示：")
    search_results = manager.search_tasks("Python")
    manager.print_tasks(search_results, "搜索'Python'的结果")
    
    print("\n9. 特殊任务查看：")
    overdue_tasks = manager.get_overdue_tasks()
    manager.print_tasks(overdue_tasks, "过期任务")
    
    today_tasks = manager.get_today_tasks()
    manager.print_tasks(today_tasks, "今天到期的任务")
    
    upcoming_tasks = manager.get_upcoming_tasks(7)
    manager.print_tasks(upcoming_tasks, "7天内到期的任务")
    
    print("\n10. 任务详情查看：")
    if task1:
        print(task1.get_detailed_info())
    
    print("\n11. 统计信息：")
    manager.print_statistics()
    
    print("\n12. 排序演示：")
    # 按优先级排序（高优先级在前）
    priority_order = {Priority.HIGH: 3, Priority.MEDIUM: 2, Priority.LOW: 1}
    sorted_tasks = manager.list_tasks(
        sort_key=lambda t: priority_order[t.priority], 
        reverse=True
    )
    manager.print_tasks(sorted_tasks, "按优先级排序的任务")
    
    print("\n13. 过滤演示：")
    # 过滤未完成的高优先级任务
    filtered_tasks = manager.list_tasks(
        filter_func=lambda t: t.priority == Priority.HIGH and t.status != Status.COMPLETED
    )
    manager.print_tasks(filtered_tasks, "未完成的高优先级任务")
    
    print("\n14. 任务管理操作：")
    # 更新任务
    if task5:
        manager.update_task(
            task5.id, 
            description="阅读《Python编程》第5-6章",
            priority=Priority.HIGH
        )
    
    # 删除任务
    if task4:
        manager.remove_task(task4.id)
    
    print("\n15. 最终任务列表：")
    manager.print_tasks()
    manager.print_statistics()

if __name__ == "__main__":
    demo_task_manager()

print("\n=== 第一部分完成 ===")
print("\n🎉 恭喜！你已经完成了任务管理系统的核心功能！")
print("\n💡 第一部分总结：")
print("✅ 实现了完整的任务类（Task）")
print("✅ 实现了任务管理器类（TaskManager）")
print("✅ 支持任务的增删改查操作")
print("✅ 实现了任务分类和优先级管理")
print("✅ 支持任务状态跟踪")
print("✅ 实现了搜索和过滤功能")
print("✅ 添加了统计和报告功能")
print("✅ 使用了枚举、日期时间等高级特性")

print("\n🚀 明天我们将添加：")
print("1. 数据持久化（保存到文件）")
print("2. 用户界面优化")
print("3. 数据导入导出功能")
print("4. 更多高级功能")
print("5. 错误处理和异常管理")

print("\n继续加油！你正在构建一个真正有用的应用程序！💪")