# 第6天：综合项目开发（上）

## 🎯 学习目标

今天我们将开始一个综合项目，整合前面学到的所有知识：变量、数据类型、控制流、函数和面向对象编程。

- 设计和规划一个完整的项目
- 运用所有学过的Python概念
- 学习项目结构和代码组织
- 实现数据持久化（文件存储）
- 添加错误处理和用户体验优化

## 📚 项目概述

我们将创建一个**个人任务管理系统**，包含以下功能：

### 核心功能
1. **任务管理**：添加、删除、修改、查看任务
2. **分类管理**：任务分类和标签
3. **优先级管理**：设置任务优先级
4. **进度跟踪**：任务状态管理
5. **数据持久化**：保存到文件，程序重启后数据不丢失

### 高级功能
1. **搜索和过滤**：按关键词、分类、状态搜索
2. **统计报告**：任务完成情况统计
3. **提醒功能**：到期任务提醒
4. **数据导出**：导出任务列表

## 🏗️ 项目架构设计

### 1. 类设计

```python
# 任务类
class Task:
    - id: 唯一标识
    - title: 任务标题
    - description: 任务描述
    - category: 任务分类
    - priority: 优先级（高、中、低）
    - status: 状态（待办、进行中、已完成）
    - created_date: 创建日期
    - due_date: 截止日期
    - completed_date: 完成日期

# 任务管理器类
class TaskManager:
    - tasks: 任务列表
    - categories: 分类列表
    - 增删改查方法
    - 搜索和过滤方法
    - 统计方法

# 数据存储类
class DataStorage:
    - 保存数据到文件
    - 从文件加载数据
    - 数据备份和恢复

# 用户界面类
class TaskUI:
    - 显示菜单
    - 处理用户输入
    - 格式化输出
```

### 2. 文件结构

```
task_manager/
├── main.py              # 主程序入口
├── models/
│   ├── __init__.py
│   ├── task.py          # 任务类
│   └── task_manager.py  # 任务管理器类
├── storage/
│   ├── __init__.py
│   └── data_storage.py  # 数据存储类
├── ui/
│   ├── __init__.py
│   └── console_ui.py    # 控制台界面类
├── utils/
│   ├── __init__.py
│   └── helpers.py       # 辅助函数
└── data/
    ├── tasks.json       # 任务数据文件
    └── backup/          # 备份目录
```

## 💻 核心代码实现

### 1. 任务类（Task）

```python
from datetime import datetime
from enum import Enum

class Priority(Enum):
    LOW = "低"
    MEDIUM = "中"
    HIGH = "高"

class Status(Enum):
    TODO = "待办"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"

class Task:
    def __init__(self, title, description="", category="默认", 
                 priority=Priority.MEDIUM, due_date=None):
        self.id = self._generate_id()
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = Status.TODO
        self.created_date = datetime.now()
        self.due_date = due_date
        self.completed_date = None
    
    def _generate_id(self):
        """生成唯一ID"""
        import uuid
        return str(uuid.uuid4())[:8]
    
    def mark_completed(self):
        """标记为已完成"""
        self.status = Status.COMPLETED
        self.completed_date = datetime.now()
    
    def mark_in_progress(self):
        """标记为进行中"""
        self.status = Status.IN_PROGRESS
    
    def is_overdue(self):
        """检查是否过期"""
        if self.due_date and self.status != Status.COMPLETED:
            return datetime.now() > self.due_date
        return False
    
    def to_dict(self):
        """转换为字典（用于JSON序列化）"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'priority': self.priority.value,
            'status': self.status.value,
            'created_date': self.created_date.isoformat(),
            'due_date': self.due_date.isoformat() if self.due_date else None,
            'completed_date': self.completed_date.isoformat() if self.completed_date else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """从字典创建任务对象"""
        task = cls(data['title'], data['description'], data['category'])
        task.id = data['id']
        task.priority = Priority(data['priority'])
        task.status = Status(data['status'])
        task.created_date = datetime.fromisoformat(data['created_date'])
        
        if data['due_date']:
            task.due_date = datetime.fromisoformat(data['due_date'])
        if data['completed_date']:
            task.completed_date = datetime.fromisoformat(data['completed_date'])
        
        return task
```

### 2. 任务管理器类（TaskManager）

```python
class TaskManager:
    def __init__(self):
        self.tasks = []
        self.categories = set(['默认', '工作', '学习', '生活', '健康'])
    
    def add_task(self, task):
        """添加任务"""
        self.tasks.append(task)
        self.categories.add(task.category)
        return task.id
    
    def remove_task(self, task_id):
        """删除任务"""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def get_task(self, task_id):
        """获取任务"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def update_task(self, task_id, **kwargs):
        """更新任务"""
        task = self.get_task(task_id)
        if task:
            for key, value in kwargs.items():
                if hasattr(task, key):
                    setattr(task, key, value)
            return True
        return False
    
    def get_tasks_by_category(self, category):
        """按分类获取任务"""
        return [task for task in self.tasks if task.category == category]
    
    def get_tasks_by_status(self, status):
        """按状态获取任务"""
        return [task for task in self.tasks if task.status == status]
    
    def search_tasks(self, keyword):
        """搜索任务"""
        keyword = keyword.lower()
        return [task for task in self.tasks 
                if keyword in task.title.lower() 
                or keyword in task.description.lower()]
    
    def get_overdue_tasks(self):
        """获取过期任务"""
        return [task for task in self.tasks if task.is_overdue()]
    
    def get_statistics(self):
        """获取统计信息"""
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t.status == Status.COMPLETED])
        in_progress = len([t for t in self.tasks if t.status == Status.IN_PROGRESS])
        todo = len([t for t in self.tasks if t.status == Status.TODO])
        overdue = len(self.get_overdue_tasks())
        
        return {
            'total': total,
            'completed': completed,
            'in_progress': in_progress,
            'todo': todo,
            'overdue': overdue,
            'completion_rate': (completed / total * 100) if total > 0 else 0
        }
```

## 🔧 实践步骤

### 第一步：创建项目结构
1. 创建项目目录和子目录
2. 创建必要的 `__init__.py` 文件
3. 设置基本的项目框架

### 第二步：实现核心类
1. 实现 Task 类
2. 实现 TaskManager 类
3. 添加基本的增删改查功能

### 第三步：添加数据持久化
1. 实现 DataStorage 类
2. 添加 JSON 文件读写功能
3. 实现数据备份机制

### 第四步：创建用户界面
1. 实现控制台菜单系统
2. 添加用户输入处理
3. 美化输出格式

## 💡 设计原则

### 1. 单一职责原则
每个类只负责一个功能：
- Task：表示单个任务
- TaskManager：管理任务集合
- DataStorage：处理数据存储
- TaskUI：处理用户交互

### 2. 开闭原则
设计时考虑扩展性：
- 使用枚举定义状态和优先级
- 预留接口用于添加新功能
- 使用配置文件管理设置

### 3. 依赖倒置原则
高层模块不依赖低层模块：
- 使用抽象接口
- 便于测试和维护

## 🎯 今天的任务

1. **理解项目架构**：分析类设计和文件结构
2. **创建项目框架**：建立目录结构和基础文件
3. **实现核心类**：完成 Task 和 TaskManager 类
4. **测试基本功能**：验证增删改查操作
5. **准备明天的工作**：规划数据存储和用户界面

## 📝 小结

今天我们：

- **学习了项目设计**：如何规划一个完整的项目
- **理解了类的协作**：多个类如何协同工作
- **掌握了代码组织**：如何组织项目文件结构
- **实践了面向对象设计**：应用设计原则

这是一个真实的项目开发过程，涉及：
- 需求分析
- 架构设计
- 代码实现
- 测试验证

## 🚀 下一步

明天我们将：
1. 完善数据持久化功能
2. 实现用户界面
3. 添加高级功能
4. 优化用户体验
5. 完成整个项目

继续加油！你正在学习真正的软件开发技能！ 💪