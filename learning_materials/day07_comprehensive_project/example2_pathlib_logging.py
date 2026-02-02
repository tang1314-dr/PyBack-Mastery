#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例2：文件路径处理和日志记录

这个程序展示如何使用pathlib模块进行文件路径操作，以及如何使用logging模块记录程序运行日志
学习目标：
- 掌握pathlib模块的使用
- 学会进行跨平台的文件路径操作
- 掌握logging模块的配置和使用
- 理解不同日志级别的应用场景
"""

import logging
from pathlib import Path
import os
import shutil
from datetime import datetime
import sys

print("=== 文件路径处理和日志记录示例 ===\n")

# 1. pathlib基本使用
print("1. pathlib基本操作：")

# 创建路径对象
current_dir = Path.cwd()  # 当前工作目录
home_dir = Path.home()    # 用户主目录
temp_dir = Path("temp_demo")

print(f"当前目录：{current_dir}")
print(f"用户主目录：{home_dir}")
print(f"临时目录：{temp_dir}")
print(f"临时目录绝对路径：{temp_dir.absolute()}")
print()

# 路径组合和操作
data_dir = temp_dir / "data"
logs_dir = temp_dir / "logs"
config_file = temp_dir / "config" / "settings.json"

print("路径组合：")
print(f"数据目录：{data_dir}")
print(f"日志目录：{logs_dir}")
print(f"配置文件：{config_file}")
print()

# 路径属性
sample_file = Path("example.txt")
print("路径属性：")
print(f"文件名：{sample_file.name}")
print(f"文件名（无扩展名）：{sample_file.stem}")
print(f"扩展名：{sample_file.suffix}")
print(f"父目录：{sample_file.parent}")
print(f"所有父目录：{list(sample_file.parents)}")
print()

# 2. 目录和文件操作
print("2. 目录和文件操作：")

# 创建目录结构
temp_dir.mkdir(exist_ok=True)
data_dir.mkdir(exist_ok=True)
logs_dir.mkdir(exist_ok=True)
config_file.parent.mkdir(parents=True, exist_ok=True)

print(f"✅ 创建目录结构：{temp_dir}")

# 创建一些示例文件
files_to_create = [
    data_dir / "users.txt",
    data_dir / "products.csv",
    data_dir / "orders.json",
    logs_dir / "app.log",
    logs_dir / "error.log",
    config_file
]

for file_path in files_to_create:
    file_path.write_text(f"这是文件：{file_path.name}\n创建时间：{datetime.now()}", encoding='utf-8')
    print(f"📄 创建文件：{file_path}")

print()

# 遍历目录
print("3. 目录遍历：")
print(f"遍历 {temp_dir} 目录：")

# 遍历所有文件
for item in temp_dir.rglob("*"):
    if item.is_file():
        size = item.stat().st_size
        print(f"  📄 {item.relative_to(temp_dir)} ({size} 字节)")
    elif item.is_dir():
        print(f"  📁 {item.relative_to(temp_dir)}/")

print()

# 按模式查找文件
print("按模式查找文件：")
print("所有 .txt 文件：")
for txt_file in temp_dir.rglob("*.txt"):
    print(f"  {txt_file.relative_to(temp_dir)}")

print("所有 log 文件：")
for log_file in temp_dir.rglob("*.log"):
    print(f"  {log_file.relative_to(temp_dir)}")
print()

# 4. 日志系统配置
print("4. 日志系统配置：")

# 创建日志配置
def setup_logging(log_dir):
    """设置日志系统"""
    log_dir = Path(log_dir)
    log_dir.mkdir(exist_ok=True)
    
    # 创建日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 创建根日志器
    logger = logging.getLogger('demo_app')
    logger.setLevel(logging.DEBUG)
    
    # 清除现有处理器
    logger.handlers.clear()
    
    # 文件处理器 - 所有日志
    file_handler = logging.FileHandler(
        log_dir / 'app.log', 
        encoding='utf-8'
    )
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    
    # 文件处理器 - 仅错误日志
    error_handler = logging.FileHandler(
        log_dir / 'error.log', 
        encoding='utf-8'
    )
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)
    
    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter('%(levelname)s: %(message)s')
    console_handler.setFormatter(console_formatter)
    
    # 添加处理器
    logger.addHandler(file_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)
    
    return logger

# 设置日志系统
logger = setup_logging(logs_dir)
print("✅ 日志系统已配置")
print()

# 5. 日志使用示例
print("5. 日志使用示例：")

class FileManager:
    """文件管理器示例类"""
    
    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)
        self.logger = logging.getLogger('demo_app.file_manager')
        self.logger.info(f"文件管理器初始化，基础目录：{self.base_dir}")
    
    def create_file(self, file_path, content=""):
        """创建文件"""
        try:
            full_path = self.base_dir / file_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            
            self.logger.debug(f"准备创建文件：{full_path}")
            
            full_path.write_text(content, encoding='utf-8')
            
            self.logger.info(f"文件创建成功：{file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"文件创建失败：{file_path}，错误：{e}")
            return False
    
    def read_file(self, file_path):
        """读取文件"""
        try:
            full_path = self.base_dir / file_path
            
            if not full_path.exists():
                self.logger.warning(f"文件不存在：{file_path}")
                return None
            
            self.logger.debug(f"读取文件：{full_path}")
            content = full_path.read_text(encoding='utf-8')
            
            self.logger.info(f"文件读取成功：{file_path}，长度：{len(content)} 字符")
            return content
            
        except Exception as e:
            self.logger.error(f"文件读取失败：{file_path}，错误：{e}")
            return None
    
    def delete_file(self, file_path):
        """删除文件"""
        try:
            full_path = self.base_dir / file_path
            
            if not full_path.exists():
                self.logger.warning(f"要删除的文件不存在：{file_path}")
                return False
            
            full_path.unlink()
            self.logger.info(f"文件删除成功：{file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"文件删除失败：{file_path}，错误：{e}")
            return False
    
    def list_files(self, pattern="*"):
        """列出文件"""
        try:
            self.logger.debug(f"列出文件，模式：{pattern}")
            
            files = list(self.base_dir.rglob(pattern))
            file_list = [f.relative_to(self.base_dir) for f in files if f.is_file()]
            
            self.logger.info(f"找到 {len(file_list)} 个文件")
            return file_list
            
        except Exception as e:
            self.logger.error(f"列出文件失败，错误：{e}")
            return []

# 使用文件管理器
print("使用文件管理器：")
file_manager = FileManager(temp_dir / "managed")

# 创建文件
file_manager.create_file("documents/readme.txt", "这是一个README文件")
file_manager.create_file("documents/notes.md", "# 笔记\n\n这是我的笔记")
file_manager.create_file("images/photo.jpg", "假装这是图片数据")

# 读取文件
content = file_manager.read_file("documents/readme.txt")
if content:
    print(f"文件内容：{content[:50]}...")

# 列出文件
files = file_manager.list_files("*.txt")
print(f"找到的txt文件：{files}")

# 尝试读取不存在的文件（产生警告日志）
file_manager.read_file("nonexistent.txt")

# 尝试删除文件时产生错误（模拟权限问题）
try:
    # 创建一个只读文件来模拟删除错误
    readonly_file = temp_dir / "managed" / "readonly.txt"
    readonly_file.write_text("只读文件")
    readonly_file.chmod(0o444)  # 设置为只读
    
    file_manager.delete_file("readonly.txt")
except Exception as e:
    logger.error(f"演示错误：{e}")

print()

# 6. 日志文件分析
print("6. 日志文件分析：")

def analyze_log_file(log_file):
    """分析日志文件"""
    log_path = Path(log_file)
    
    if not log_path.exists():
        print(f"日志文件不存在：{log_file}")
        return
    
    print(f"分析日志文件：{log_path.name}")
    
    lines = log_path.read_text(encoding='utf-8').strip().split('\n')
    
    # 统计不同级别的日志
    level_counts = {'DEBUG': 0, 'INFO': 0, 'WARNING': 0, 'ERROR': 0}
    
    for line in lines:
        if line.strip():
            for level in level_counts:
                if f' - {level} - ' in line:
                    level_counts[level] += 1
                    break
    
    print(f"  总日志条数：{len([l for l in lines if l.strip()])}")
    for level, count in level_counts.items():
        if count > 0:
            print(f"  {level}: {count} 条")
    
    print(f"  文件大小：{log_path.stat().st_size} 字节")
    print()

# 分析日志文件
analyze_log_file(logs_dir / "app.log")
analyze_log_file(logs_dir / "error.log")

# 7. 路径工具函数
print("7. 实用路径工具函数：")

def get_file_info(file_path):
    """获取文件信息"""
    path = Path(file_path)
    
    if not path.exists():
        return None
    
    stat = path.stat()
    
    return {
        'name': path.name,
        'size': stat.st_size,
        'modified': datetime.fromtimestamp(stat.st_mtime),
        'is_file': path.is_file(),
        'is_dir': path.is_dir(),
        'parent': str(path.parent),
        'absolute_path': str(path.absolute())
    }

def find_files_by_size(directory, min_size=0, max_size=None):
    """按大小查找文件"""
    dir_path = Path(directory)
    found_files = []
    
    for file_path in dir_path.rglob("*"):
        if file_path.is_file():
            size = file_path.stat().st_size
            if size >= min_size and (max_size is None or size <= max_size):
                found_files.append((file_path, size))
    
    return sorted(found_files, key=lambda x: x[1], reverse=True)

# 使用工具函数
print("文件信息示例：")
for file_path in temp_dir.rglob("*.txt"):
    info = get_file_info(file_path)
    if info:
        print(f"  {info['name']}: {info['size']} 字节, 修改时间: {info['modified'].strftime('%Y-%m-%d %H:%M:%S')}")

print("\n按大小查找文件（0-100字节）：")
small_files = find_files_by_size(temp_dir, max_size=100)
for file_path, size in small_files[:5]:  # 只显示前5个
    print(f"  {file_path.relative_to(temp_dir)}: {size} 字节")

# 8. 清理
print("\n8. 清理临时文件：")
if temp_dir.exists():
    shutil.rmtree(temp_dir)
    print(f"🗑️ 已清理临时目录：{temp_dir}")

print("\n=== 文件路径处理和日志记录示例完成 ===")