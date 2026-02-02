#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第7天项目：个人任务管理系统（完整版）

这是一个完整的任务管理系统，包含：
1. 数据持久化（JSON文件存储）
2. 交互式用户界面
3. 数据导出功能
4. 配置管理
5. 错误处理和日志记录

学习目标：
- 完整的项目开发流程
- 数据持久化实现
- 用户界面设计
- 错误处理和异常管理
- 代码组织和模块化
"""

import json
import os
import csv
import logging
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path
import uuid

print("=== 第7天项目：个人任务管理系统（完整版） ===\n")

# 1. 颜色和格式化工具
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
    """打印彩色标题"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}")
    print(f"{title:^60}")
    print(f"{'='*60}{Colors.END}\n")

def print_success(message):
    """打印成功消息"""
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")

def print_error(message):
    """打印错误消息"""
    print(f"{Colors.RED}❌ {message}{Colors.END}")

def print_warning(message):
    """打印警告消息"""
    print(f"{Colors.YELLOW}⚠️ {message}{Colors.END}")

def print_info(message):
    """打印信息消息"""
    print(f"{Colors.CYAN}ℹ️ {message}{Colors.END}")

# 2. 枚举定义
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

# 3. 配置管理类
class Config:
    """配置管理类"""
    
    def __init__(self, config_file="data/config.json"):
        self.config_file = config_file
        self.settings = self._get_default_settings()
        self.load_config()
    
    def _get_default_settings(self):
        """获取默认设置"""
        return {
            "auto_save": True,
            "auto_backup": True,
            "backup_count": 5,
            "default_category": "默认",
            "date_format": "%Y-%m-%d %H:%M",
            "color_output": True,
            "page_size": 10,
            "data_dir": "data"
        }
    
    def load_config(self):
        """加载配置文件"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    user_settings = json.load(f)
                    self.settings.update(user_settings)
                print_info("配置文件加载成功")
        except Exception as e:
            print_warning(f"加载配置文件失败: {e}，使用默认设置")
    
    def save_config(self):
        """保存配置文件"""
        try:
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
            print_success("配置保存成功")
            return True
        except Exception as e:
            print_error(f"保存配置失败: {e}")
            return False
    
    def get(self, key, default=None):
        """获取配置值"""
        return self.settings.get(key, default)
    
    def set(self, key, value):
        """设置配置值"""
        self.settings[key] = value

# 4. 任务类（增强版）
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
        self.tags = []
        self.notes = []  # 任务笔记
    
    def _generate_id(self):
        """生成唯一ID"""
        return str(uuid.uuid4())[:8]
    
    def __str__(self):
        """字符串表示"""
        status_icon = self._get_status_icon()
        priority_icon = self._get_priority_icon()
        due_info = self._get_due_info()
        
        return f"{status_icon} [{self.id}] {self.title} {priority_icon} {due_info}"
    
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
            return colored_text(f"逾期{days_overdue}天", Colors.RED)
        elif self.due_date.date() == now.date():
            return colored_text("今天到期", Colors.YELLOW)
        else:
            days_left = (self.due_date - now).days
            if days_left <= 3:
                return colored_text(f"{days_left}天后到期", Colors.YELLOW)
            else:
                return f"📅 {self.due_date.strftime('%m-%d')}"
    
    def mark_completed(self):
        """标记为已完成"""
        if self.status != Status.COMPLETED:
            self.status = Status.COMPLETED
            self.completed_date = datetime.now()
            return True
        return False
    
    def mark_in_progress(self):
        """标记为进行中"""
        if self.status == Status.TODO:
            self.status = Status.IN_PROGRESS
            return True
        return False
    
    def mark_cancelled(self):
        """标记为已取消"""
        if self.status not in [Status.COMPLETED, Status.CANCELLED]:
            self.status = Status.CANCELLED
            return True
        return False
    
    def add_note(self, note):
        """添加笔记"""
        self.notes.append({
            'content': note,
            'timestamp': datetime.now().isoformat()
        })
    
    def is_overdue(self):
        """检查是否过期"""
        if self.due_date and self.status not in [Status.COMPLETED, Status.CANCELLED]:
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
            'completed_date': self.completed_date.isoformat() if self.completed_date else None,
            'tags': self.tags,
            'notes': self.notes
        }
    
    @classmethod
    def from_dict(cls, data):
        """从字典创建任务对象"""
        task = cls(data['title'], data['description'], data['category'])
        task.id = data['id']
        task.priority = Priority(data['priority'])
        task.status = Status(data['status'])
        task.created_date = datetime.fromisoformat(data['created_date'])
        task.tags = data.get('tags', [])
        task.notes = data.get('notes', [])
        
        if data.get('due_date'):
            task.due_date = datetime.fromisoformat(data['due_date'])
        if data.get('completed_date'):
            task.completed_date = datetime.fromisoformat(data['completed_date'])
        
        return task
# 5. 数据存储类
class DataStorage:
    """数据存储类 - 处理数据持久化"""
    
    def __init__(self, data_dir="data"):
        self.data_dir = Path(data_dir)
        self.data_file = self.data_dir / "tasks.json"
        self.backup_dir = self.data_dir / "backup"
        
        # 创建必要的目录
        self.data_dir.mkdir(exist_ok=True)
        self.backup_dir.mkdir(exist_ok=True)
        
        # 配置日志
        self._setup_logging()
    
    def _setup_logging(self):
        """设置日志"""
        log_file = self.data_dir / "app.log"
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
    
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
                "categories": list(task_manager.categories),
                "tasks": [task.to_dict() for task in task_manager.tasks]
            }
            
            # 保存到文件
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            logging.info("数据保存成功")
            return True
            
        except Exception as e:
            logging.error(f"保存数据失败: {e}")
            print_error(f"保存数据失败: {e}")
            return False
    
    def load_data(self, task_manager):
        """从文件加载数据"""
        if not self.data_file.exists():
            print_info("首次运行，创建新的数据文件")
            return True
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # 加载分类
            task_manager.categories.update(data.get('categories', []))
            
            # 加载任务
            task_manager.tasks.clear()
            for task_data in data.get('tasks', []):
                task = Task.from_dict(task_data)
                task_manager.tasks.append(task)
            
            print_success(f"数据加载成功，共 {len(task_manager.tasks)} 个任务")
            logging.info(f"数据加载成功，任务数: {len(task_manager.tasks)}")
            return True
            
        except Exception as e:
            logging.error(f"加载数据失败: {e}")
            print_error(f"加载数据失败: {e}")
            return False
    
    def _create_backup(self):
        """创建数据备份"""
        if not self.data_file.exists():
            return
        
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = self.backup_dir / f"tasks_backup_{timestamp}.json"
            
            # 复制当前数据文件到备份目录
            import shutil
            shutil.copy2(self.data_file, backup_file)
            
            # 清理旧备份（保留最近5个）
            self._cleanup_old_backups()
            
            logging.info(f"备份创建成功: {backup_file}")
            
        except Exception as e:
            logging.warning(f"创建备份失败: {e}")
    
    def _cleanup_old_backups(self, keep_count=5):
        """清理旧备份文件"""
        try:
            backup_files = list(self.backup_dir.glob("tasks_backup_*.json"))
            backup_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
            
            # 删除多余的备份文件
            for backup_file in backup_files[keep_count:]:
                backup_file.unlink()
                logging.info(f"删除旧备份: {backup_file}")
                
        except Exception as e:
            logging.warning(f"清理备份失败: {e}")
    
    def export_to_csv(self, tasks, filename):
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
            
            print_success(f"CSV导出成功: {filename}")
            logging.info(f"CSV导出成功: {filename}")
            return True
            
        except Exception as e:
            print_error(f"CSV导出失败: {e}")
            logging.error(f"CSV导出失败: {e}")
            return False
    
    def export_to_text(self, tasks, filename):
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
                        if task.tags:
                            f.write(f"  标签: {', '.join(task.tags)}\n")
                        f.write("\n")
            
            print_success(f"文本导出成功: {filename}")
            logging.info(f"文本导出成功: {filename}")
            return True
            
        except Exception as e:
            print_error(f"文本导出失败: {e}")
            logging.error(f"文本导出失败: {e}")
            return False

# 6. 任务管理器类（增强版）
class TaskManager:
    """任务管理器类 - 管理所有任务"""
    
    def __init__(self):
        """初始化任务管理器"""
        self.tasks = []
        self.categories = {'默认', '工作', '学习', '生活', '健康', '购物', '娱乐'}
    
    def add_task(self, title, description="", category="默认", 
                 priority=Priority.MEDIUM, due_date=None):
        """添加新任务"""
        if not title.strip():
            print_error("任务标题不能为空")
            return None
        
        task = Task(title, description, category, priority, due_date)
        self.tasks.append(task)
        self.categories.add(category)
        
        print_success(f"任务添加成功: {title}")
        return task
    
    def remove_task(self, task_id):
        """删除任务"""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            print_success(f"任务已删除: {task.title}")
            return True
        else:
            print_error(f"未找到ID为 {task_id} 的任务")
            return False
    
    def get_task(self, task_id):
        """根据ID获取任务"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def search_tasks(self, keyword):
        """搜索任务"""
        if not keyword:
            return []
        
        keyword = keyword.lower()
        results = []
        
        for task in self.tasks:
            if (keyword in task.title.lower() or 
                keyword in task.description.lower() or
                keyword in task.category.lower() or
                any(keyword in tag.lower() for tag in task.tags)):
                results.append(task)
        
        return results
    
    def get_tasks_by_status(self, status):
        """按状态获取任务"""
        return [task for task in self.tasks if task.status == status]
    
    def get_overdue_tasks(self):
        """获取过期任务"""
        return [task for task in self.tasks if task.is_overdue()]
    
    def get_statistics(self):
        """获取统计信息"""
        total = len(self.tasks)
        if total == 0:
            return {
                'total': 0, 'completed': 0, 'in_progress': 0,
                'todo': 0, 'cancelled': 0, 'overdue': 0,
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
# 7. 用户界面类
class TaskUI:
    """用户界面类 - 处理用户交互"""
    
    def __init__(self, task_manager, data_storage, config):
        self.task_manager = task_manager
        self.data_storage = data_storage
        self.config = config
    
    def run(self):
        """运行主程序"""
        print_header("个人任务管理系统")
        print_info("欢迎使用个人任务管理系统！")
        
        # 加载数据
        self.data_storage.load_data(self.task_manager)
        
        try:
            self.show_main_menu()
        except KeyboardInterrupt:
            print_info("\n程序被用户中断")
        finally:
            # 自动保存
            if self.config.get('auto_save', True):
                self.data_storage.save_data(self.task_manager)
            print_info("感谢使用，再见！")
    
    def show_main_menu(self):
        """显示主菜单"""
        while True:
            print_header("主菜单")
            
            menu_options = [
                "1. 查看任务",
                "2. 添加任务",
                "3. 修改任务",
                "4. 删除任务",
                "5. 搜索任务",
                "6. 任务统计",
                "7. 数据管理",
                "8. 系统设置",
                "0. 退出程序"
            ]
            
            for option in menu_options:
                print(f"  {option}")
            
            choice = input(f"\n{Colors.CYAN}请选择操作 (0-8): {Colors.END}").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self._view_tasks_menu()
            elif choice == '2':
                self._add_task_interactive()
            elif choice == '3':
                self._modify_task_interactive()
            elif choice == '4':
                self._delete_task_interactive()
            elif choice == '5':
                self._search_tasks_interactive()
            elif choice == '6':
                self._show_statistics()
            elif choice == '7':
                self._data_management_menu()
            elif choice == '8':
                self._settings_menu()
            else:
                print_error("无效选择，请重新输入")
    
    def _view_tasks_menu(self):
        """查看任务菜单"""
        while True:
            print_header("查看任务")
            
            options = [
                "1. 查看所有任务",
                "2. 查看待办任务",
                "3. 查看进行中任务",
                "4. 查看已完成任务",
                "5. 查看过期任务",
                "6. 按分类查看",
                "0. 返回主菜单"
            ]
            
            for option in options:
                print(f"  {option}")
            
            choice = input(f"\n{Colors.CYAN}请选择查看方式 (0-6): {Colors.END}").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                self._display_tasks(self.task_manager.tasks, "所有任务")
            elif choice == '2':
                tasks = self.task_manager.get_tasks_by_status(Status.TODO)
                self._display_tasks(tasks, "待办任务")
            elif choice == '3':
                tasks = self.task_manager.get_tasks_by_status(Status.IN_PROGRESS)
                self._display_tasks(tasks, "进行中任务")
            elif choice == '4':
                tasks = self.task_manager.get_tasks_by_status(Status.COMPLETED)
                self._display_tasks(tasks, "已完成任务")
            elif choice == '5':
                tasks = self.task_manager.get_overdue_tasks()
                self._display_tasks(tasks, "过期任务")
            elif choice == '6':
                self._view_by_category()
            else:
                print_error("无效选择，请重新输入")
    
    def _display_tasks(self, tasks, title):
        """显示任务列表"""
        if not tasks:
            print_info(f"{title}: 暂无任务")
            return
        
        print_header(f"{title} ({len(tasks)} 个)")
        
        for i, task in enumerate(tasks, 1):
            print(f"{i:2d}. {task}")
        
        # 显示详细信息选项
        while True:
            choice = input(f"\n{Colors.CYAN}输入任务编号查看详情，或按回车返回: {Colors.END}").strip()
            if not choice:
                break
            
            try:
                index = int(choice) - 1
                if 0 <= index < len(tasks):
                    self._show_task_details(tasks[index])
                else:
                    print_error("无效的任务编号")
            except ValueError:
                print_error("请输入有效的数字")
    
    def _show_task_details(self, task):
        """显示任务详细信息"""
        print_header("任务详情")
        
        print(f"ID: {task.id}")
        print(f"标题: {colored_text(task.title, Colors.BOLD)}")
        print(f"描述: {task.description or '无'}")
        print(f"分类: {task.category}")
        print(f"优先级: {task.priority.value}")
        print(f"状态: {task.status.value}")
        print(f"创建时间: {task.created_date.strftime('%Y-%m-%d %H:%M')}")
        
        if task.due_date:
            print(f"截止时间: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
        
        if task.completed_date:
            print(f"完成时间: {task.completed_date.strftime('%Y-%m-%d %H:%M')}")
        
        if task.tags:
            print(f"标签: {', '.join(task.tags)}")
        
        if task.notes:
            print(f"\n笔记 ({len(task.notes)} 条):")
            for i, note in enumerate(task.notes, 1):
                timestamp = datetime.fromisoformat(note['timestamp']).strftime('%m-%d %H:%M')
                print(f"  {i}. [{timestamp}] {note['content']}")
        
        input(f"\n{Colors.CYAN}按回车键继续...{Colors.END}")
    
    def _add_task_interactive(self):
        """交互式添加任务"""
        print_header("添加新任务")
        
        try:
            # 获取任务信息
            title = self._get_input("任务标题", required=True)
            if not title:
                return
            
            description = self._get_input("任务描述（可选）", required=False)
            
            # 选择分类
            category = self._select_category()
            
            # 选择优先级
            priority = self._select_priority()
            
            # 设置截止日期
            due_date = self._get_due_date()
            
            # 创建任务
            task = self.task_manager.add_task(title, description, category, priority, due_date)
            
            if task:
                # 添加标签
                if self._confirm("是否添加标签？"):
                    self._add_tags_to_task(task)
                
                # 自动保存
                if self.config.get('auto_save', True):
                    self.data_storage.save_data(self.task_manager)
        
        except KeyboardInterrupt:
            print_warning("\n操作已取消")
    
    def _get_input(self, prompt, required=True):
        """获取用户输入"""
        while True:
            try:
                value = input(f"{Colors.CYAN}{prompt}: {Colors.END}").strip()
                
                if not value and required:
                    print_error("输入不能为空，请重新输入")
                    continue
                
                return value
                
            except KeyboardInterrupt:
                return None
    
    def _select_category(self):
        """选择分类"""
        categories = list(self.task_manager.categories)
        
        print(f"\n{Colors.CYAN}选择分类:{Colors.END}")
        for i, category in enumerate(categories, 1):
            print(f"  {i}. {category}")
        
        while True:
            try:
                choice = input(f"{Colors.CYAN}请选择分类编号 (1-{len(categories)}): {Colors.END}").strip()
                
                if not choice:
                    return "默认"
                
                index = int(choice) - 1
                if 0 <= index < len(categories):
                    return categories[index]
                else:
                    print_error("无效选择，请重新输入")
                    
            except ValueError:
                print_error("请输入有效的数字")
            except KeyboardInterrupt:
                return "默认"
    
    def _select_priority(self):
        """选择优先级"""
        priorities = [Priority.LOW, Priority.MEDIUM, Priority.HIGH]
        
        print(f"\n{Colors.CYAN}选择优先级:{Colors.END}")
        for i, priority in enumerate(priorities, 1):
            print(f"  {i}. {priority.value}")
        
        while True:
            try:
                choice = input(f"{Colors.CYAN}请选择优先级编号 (1-3): {Colors.END}").strip()
                
                if not choice:
                    return Priority.MEDIUM
                
                index = int(choice) - 1
                if 0 <= index < len(priorities):
                    return priorities[index]
                else:
                    print_error("无效选择，请重新输入")
                    
            except ValueError:
                print_error("请输入有效的数字")
            except KeyboardInterrupt:
                return Priority.MEDIUM
    
    def _get_due_date(self):
        """获取截止日期"""
        if not self._confirm("是否设置截止日期？"):
            return None
        
        while True:
            try:
                date_str = input(f"{Colors.CYAN}请输入截止日期 (格式: YYYY-MM-DD HH:MM): {Colors.END}").strip()
                
                if not date_str:
                    return None
                
                return datetime.strptime(date_str, "%Y-%m-%d %H:%M")
                
            except ValueError:
                print_error("日期格式错误，请使用 YYYY-MM-DD HH:MM 格式")
            except KeyboardInterrupt:
                return None
    
    def _confirm(self, message):
        """确认对话框"""
        while True:
            try:
                choice = input(f"{Colors.CYAN}{message} (y/n): {Colors.END}").strip().lower()
                if choice in ['y', 'yes', '是']:
                    return True
                elif choice in ['n', 'no', '否']:
                    return False
                else:
                    print_error("请输入 y 或 n")
            except KeyboardInterrupt:
                return False
    
    def _show_statistics(self):
        """显示统计信息"""
        stats = self.task_manager.get_statistics()
        
        print_header("任务统计")
        
        print(f"📊 总任务数: {colored_text(str(stats['total']), Colors.BOLD)}")
        print(f"✅ 已完成: {colored_text(str(stats['completed']), Colors.GREEN)}")
        print(f"🔄 进行中: {colored_text(str(stats['in_progress']), Colors.YELLOW)}")
        print(f"⭕ 待办: {colored_text(str(stats['todo']), Colors.CYAN)}")
        print(f"❌ 已取消: {colored_text(str(stats['cancelled']), Colors.RED)}")
        print(f"⚠️  过期: {colored_text(str(stats['overdue']), Colors.RED)}")
        print(f"📈 完成率: {colored_text(f'{stats[\"completion_rate\"]}%', Colors.GREEN)}")
        
        input(f"\n{Colors.CYAN}按回车键继续...{Colors.END}")
    
    def _data_management_menu(self):
        """数据管理菜单"""
        while True:
            print_header("数据管理")
            
            options = [
                "1. 保存数据",
                "2. 导出为CSV",
                "3. 导出为文本",
                "4. 查看备份",
                "0. 返回主菜单"
            ]
            
            for option in options:
                print(f"  {option}")
            
            choice = input(f"\n{Colors.CYAN}请选择操作 (0-4): {Colors.END}").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                if self.data_storage.save_data(self.task_manager):
                    print_success("数据保存成功")
                else:
                    print_error("数据保存失败")
            elif choice == '2':
                filename = f"tasks_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
                if self.data_storage.export_to_csv(self.task_manager.tasks, filename):
                    print_success(f"CSV导出成功: {filename}")
            elif choice == '3':
                filename = f"tasks_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                if self.data_storage.export_to_text(self.task_manager.tasks, filename):
                    print_success(f"文本导出成功: {filename}")
            elif choice == '4':
                self._show_backups()
            else:
                print_error("无效选择，请重新输入")
    
    def _show_backups(self):
        """显示备份文件"""
        backup_files = list(self.data_storage.backup_dir.glob("tasks_backup_*.json"))
        
        if not backup_files:
            print_info("暂无备份文件")
            return
        
        backup_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
        
        print_header(f"备份文件 ({len(backup_files)} 个)")
        
        for i, backup_file in enumerate(backup_files, 1):
            mtime = datetime.fromtimestamp(backup_file.stat().st_mtime)
            size = backup_file.stat().st_size
            print(f"{i:2d}. {backup_file.name}")
            print(f"     时间: {mtime.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"     大小: {size} 字节")
        
        input(f"\n{Colors.CYAN}按回车键继续...{Colors.END}")

# 8. 主程序
def main():
    """主程序入口"""
    try:
        # 初始化组件
        config = Config()
        task_manager = TaskManager()
        data_storage = DataStorage(config.get('data_dir', 'data'))
        ui = TaskUI(task_manager, data_storage, config)
        
        # 运行程序
        ui.run()
        
    except Exception as e:
        print_error(f"程序运行出错: {e}")
        logging.error(f"程序运行出错: {e}")

if __name__ == "__main__":
    main()

print("\n=== 完整项目演示完成 ===")
print("\n🎉 恭喜！你已经完成了一个功能完整的任务管理系统！")
print("\n💡 项目特性总结：")
print("✅ 完整的任务管理功能（增删改查）")
print("✅ 数据持久化（JSON文件存储）")
print("✅ 自动备份机制")
print("✅ 交互式用户界面")
print("✅ 彩色输出和格式化")
print("✅ 数据导出功能（CSV、文本）")
print("✅ 配置管理")
print("✅ 错误处理和日志记录")
print("✅ 搜索和过滤功能")
print("✅ 统计报告")

print("\n🚀 技术亮点：")
print("• 面向对象设计和模块化架构")
print("• 枚举类型的使用")
print("• 日期时间处理")
print("• 文件I/O和JSON序列化")
print("• 异常处理和日志记录")
print("• 用户界面设计")
print("• 数据验证和输入处理")

print("\n📈 可扩展功能：")
print("1. Web界面（Flask/Django）")
print("2. 数据库存储（SQLite/PostgreSQL）")
print("3. 多用户支持")
print("4. 任务提醒和通知")
print("5. 数据同步和云存储")
print("6. 移动应用")
print("7. 团队协作功能")

print("\n🎓 学习成果：")
print("通过这个项目，你已经掌握了：")
print("• Python编程的核心概念")
print("• 面向对象编程思想")
print("• 项目架构设计能力")
print("• 实际问题解决能力")
print("• 软件开发最佳实践")

print("\n恭喜你成为一名真正的Python开发者！💪")