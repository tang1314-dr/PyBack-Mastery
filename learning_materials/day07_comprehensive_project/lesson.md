# 第7天：综合项目开发（下）

## 🎯 学习目标

今天我们将完成个人任务管理系统，添加数据持久化、用户界面和高级功能。

- 实现数据持久化（JSON文件存储）
- 创建友好的命令行用户界面
- 添加数据导入导出功能
- 实现配置管理和错误处理
- 优化用户体验和代码质量

## 📚 今天要完成的功能

### 1. 数据持久化
- JSON文件存储和读取
- 自动备份机制
- 数据迁移和版本管理

### 2. 用户界面
- 交互式命令行菜单
- 彩色输出和格式化
- 输入验证和错误提示

### 3. 高级功能
- 数据导出（CSV、TXT格式）
- 批量操作
- 配置文件管理
- 日志记录

### 4. 代码优化
- 异常处理
- 代码重构
- 性能优化
- 文档完善

## 💾 数据持久化设计

### 1. 数据存储格式

```json
{
  "version": "1.0",
  "created_date": "2024-01-01T00:00:00",
  "last_modified": "2024-01-01T12:00:00",
  "settings": {
    "auto_backup": true,
    "backup_count": 5,
    "default_category": "默认"
  },
  "categories": ["默认", "工作", "学习", "生活"],
  "tasks": [
    {
      "id": "abc12345",
      "title": "完成项目",
      "description": "完成Python学习项目",
      "category": "学习",
      "priority": "高",
      "status": "进行中",
      "created_date": "2024-01-01T10:00:00",
      "due_date": "2024-01-03T18:00:00",
      "completed_date": null,
      "tags": ["重要", "编程"]
    }
  ]
}
```

### 2. 数据存储类

```python
import json
import os
from datetime import datetime
from pathlib import Path

class DataStorage:
    def __init__(self, data_dir="data"):
        self.data_dir = Path(data_dir)
        self.data_file = self.data_dir / "tasks.json"
        self.backup_dir = self.data_dir / "backup"
        self.config_file = self.data_dir / "config.json"
        
        # 创建必要的目录
        self.data_dir.mkdir(exist_ok=True)
        self.backup_dir.mkdir(exist_ok=True)
    
    def save_data(self, task_manager):
        """保存数据到文件"""
        try:
            # 创建备份
            self._create_backup()
            
            # 准备数据
            data = {
                "version": "1.0",
                "created_date": datetime.now().isoformat(),
                "last_modified": datetime.now().isoformat(),
                "settings": self._get_default_settings(),
                "categories": list(task_manager.categories),
                "tasks": [task.to_dict() for task in task_manager.tasks]
            }
            
            # 保存到文件
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            print(f"保存数据失败: {e}")
            return False
    
    def load_data(self, task_manager):
        """从文件加载数据"""
        if not self.data_file.exists():
            return True  # 首次运行，没有数据文件
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # 加载分类
            task_manager.categories.update(data.get('categories', []))
            
            # 加载任务
            for task_data in data.get('tasks', []):
                task = Task.from_dict(task_data)
                task_manager.tasks.append(task)
            
            return True
        except Exception as e:
            print(f"加载数据失败: {e}")
            return False
```

## 🎨 用户界面设计

### 1. 彩色输出

```python
class Colors:
    """ANSI颜色代码"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def colored_text(text, color):
    """返回彩色文本"""
    return f"{color}{text}{Colors.END}"

def print_header(title):
    """打印标题"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*50}")
    print(f"{title:^50}")
    print(f"{'='*50}{Colors.END}\n")
```

### 2. 交互式菜单

```python
class TaskUI:
    def __init__(self, task_manager, data_storage):
        self.task_manager = task_manager
        self.data_storage = data_storage
    
    def show_main_menu(self):
        """显示主菜单"""
        while True:
            print_header("个人任务管理系统")
            
            menu_options = [
                "1. 查看所有任务",
                "2. 添加新任务",
                "3. 修改任务",
                "4. 删除任务",
                "5. 搜索任务",
                "6. 任务统计",
                "7. 数据管理",
                "8. 设置",
                "0. 退出程序"
            ]
            
            for option in menu_options:
                print(f"  {option}")
            
            choice = input(f"\n{Colors.CYAN}请选择操作 (0-8): {Colors.END}")
            
            if choice == '0':
                self._exit_program()
                break
            elif choice == '1':
                self._view_tasks_menu()
            elif choice == '2':
                self._add_task()
            # ... 其他选项
    
    def _get_user_input(self, prompt, input_type=str, required=True):
        """获取用户输入并验证"""
        while True:
            try:
                value = input(f"{Colors.CYAN}{prompt}: {Colors.END}")
                
                if not value.strip() and required:
                    print(f"{Colors.RED}输入不能为空，请重新输入{Colors.END}")
                    continue
                
                if input_type == int:
                    return int(value)
                elif input_type == float:
                    return float(value)
                else:
                    return value.strip()
                    
            except ValueError:
                print(f"{Colors.RED}输入格式错误，请重新输入{Colors.END}")
            except KeyboardInterrupt:
                print(f"\n{Colors.YELLOW}操作已取消{Colors.END}")
                return None
```

## 📊 数据导出功能

### 1. CSV导出

```python
import csv

def export_to_csv(tasks, filename):
    """导出任务到CSV文件"""
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['ID', '标题', '描述', '分类', '优先级', '状态', 
                         '创建时间', '截止时间', '完成时间', '标签']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for task in tasks:
                writer.writerow({
                    'ID': task.id,
                    '标题': task.title,
                    '描述': task.description,
                    '分类': task.category,
                    '优先级': task.priority.value,
                    '状态': task.status.value,
                    '创建时间': task.created_date.strftime('%Y-%m-%d %H:%M'),
                    '截止时间': task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else '',
                    '完成时间': task.completed_date.strftime('%Y-%m-%d %H:%M') if task.completed_date else '',
                    '标签': ', '.join(task.tags)
                })
        return True
    except Exception as e:
        print(f"导出CSV失败: {e}")
        return False
```

### 2. 文本报告导出

```python
def export_to_text(tasks, filename):
    """导出任务到文本文件"""
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("个人任务管理系统 - 任务报告\n")
            f.write("=" * 50 + "\n")
            f.write(f"导出时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"任务总数: {len(tasks)}\n\n")
            
            # 按分类分组
            categories = {}
            for task in tasks:
                if task.category not in categories:
                    categories[task.category] = []
                categories[task.category].append(task)
            
            for category, category_tasks in categories.items():
                f.write(f"\n【{category}】({len(category_tasks)} 个任务)\n")
                f.write("-" * 30 + "\n")
                
                for task in category_tasks:
                    f.write(f"• {task.title}\n")
                    f.write(f"  状态: {task.status.value} | 优先级: {task.priority.value}\n")
                    if task.description:
                        f.write(f"  描述: {task.description}\n")
                    if task.due_date:
                        f.write(f"  截止: {task.due_date.strftime('%Y-%m-%d %H:%M')}\n")
                    f.write("\n")
        
        return True
    except Exception as e:
        print(f"导出文本失败: {e}")
        return False
```

## ⚙️ 配置管理

### 1. 配置文件

```python
class Config:
    def __init__(self, config_file="data/config.json"):
        self.config_file = config_file
        self.settings = self._load_default_settings()
        self.load_config()
    
    def _load_default_settings(self):
        """默认设置"""
        return {
            "auto_save": True,
            "auto_backup": True,
            "backup_count": 5,
            "default_category": "默认",
            "date_format": "%Y-%m-%d %H:%M",
            "color_output": True,
            "page_size": 10
        }
    
    def load_config(self):
        """加载配置文件"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    user_settings = json.load(f)
                    self.settings.update(user_settings)
        except Exception as e:
            print(f"加载配置失败: {e}")
    
    def save_config(self):
        """保存配置文件"""
        try:
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存配置失败: {e}")
            return False
```

## 🔧 错误处理和日志

### 1. 异常处理

```python
import logging
from functools import wraps

def handle_exceptions(func):
    """异常处理装饰器"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyboardInterrupt:
            print(f"\n{Colors.YELLOW}操作已取消{Colors.END}")
            return None
        except Exception as e:
            logging.error(f"函数 {func.__name__} 发生错误: {e}")
            print(f"{Colors.RED}操作失败: {e}{Colors.END}")
            return None
    return wrapper

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data/app.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
```

## 🎯 今天的任务

1. **实现数据持久化**：完成JSON文件存储功能
2. **创建用户界面**：实现交互式命令行界面
3. **添加导出功能**：支持CSV和文本格式导出
4. **配置管理**：实现设置保存和加载
5. **错误处理**：添加异常处理和日志记录
6. **测试和优化**：全面测试所有功能

## 📝 项目结构

```
task_manager/
├── main.py                 # 主程序入口
├── models/
│   ├── __init__.py
│   ├── task.py            # 任务类
│   ├── task_manager.py    # 任务管理器
│   └── enums.py           # 枚举定义
├── storage/
│   ├── __init__.py
│   ├── data_storage.py    # 数据存储
│   └── exporters.py       # 数据导出
├── ui/
│   ├── __init__.py
│   ├── console_ui.py      # 控制台界面
│   └── colors.py          # 颜色定义
├── utils/
│   ├── __init__.py
│   ├── config.py          # 配置管理
│   ├── helpers.py         # 辅助函数
│   └── validators.py      # 输入验证
├── data/
│   ├── tasks.json         # 任务数据
│   ├── config.json        # 配置文件
│   ├── app.log           # 日志文件
│   └── backup/           # 备份目录
└── README.md             # 项目说明
```

## 🚀 扩展功能

### 1. 高级搜索
- 正则表达式搜索
- 多条件组合搜索
- 保存搜索条件

### 2. 提醒功能
- 到期提醒
- 定时提醒
- 邮件通知

### 3. 数据分析
- 任务完成趋势
- 分类统计图表
- 效率分析报告

### 4. 团队协作
- 任务分享
- 协作编辑
- 权限管理

## 💡 学习收获

通过这个综合项目，你将掌握：

- **项目架构设计**：如何组织大型项目
- **面向对象编程**：类的设计和协作
- **数据持久化**：文件存储和数据管理
- **用户界面设计**：交互式程序开发
- **错误处理**：异常管理和日志记录
- **代码组织**：模块化和可维护性
- **软件工程实践**：版本控制、测试、文档

## 🎉 项目完成

恭喜你完成了一个完整的Python应用程序！这个项目展示了：

- ✅ 扎实的Python基础知识
- ✅ 面向对象编程能力
- ✅ 项目设计和架构能力
- ✅ 实际问题解决能力
- ✅ 软件开发最佳实践

你现在已经具备了开发实际应用程序的能力！

## 🚀 下一步

项目完成后，你可以：

1. **继续优化**：添加更多功能和改进
2. **学习新技术**：Web开发、数据库、GUI等
3. **开源分享**：将项目发布到GitHub
4. **实际应用**：在日常生活中使用这个工具

继续加油！你已经是一个真正的Python开发者了！💪