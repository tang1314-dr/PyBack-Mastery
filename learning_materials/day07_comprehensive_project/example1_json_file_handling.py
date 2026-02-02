#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例1：JSON文件处理

这个程序展示如何使用JSON格式进行数据的序列化和反序列化
学习目标：
- 掌握JSON格式的基本概念
- 学会使用json模块读写文件
- 理解数据序列化和反序列化
- 掌握JSON数据的验证和错误处理
"""

import json
import os
from datetime import datetime
from pathlib import Path

print("=== JSON文件处理示例 ===\n")

# 1. 基本JSON操作
print("1. 基本JSON操作：")

# Python对象
student_data = {
    "name": "张三",
    "age": 20,
    "major": "计算机科学",
    "grades": [85, 92, 78, 96],
    "is_active": True,
    "graduation_year": None
}

# 转换为JSON字符串
json_string = json.dumps(student_data, ensure_ascii=False, indent=2)
print("Python对象转JSON字符串：")
print(json_string)
print()

# 从JSON字符串解析
parsed_data = json.loads(json_string)
print("JSON字符串转Python对象：")
print(f"姓名：{parsed_data['name']}")
print(f"平均成绩：{sum(parsed_data['grades']) / len(parsed_data['grades']):.1f}")
print()

# 2. 文件读写操作
print("2. JSON文件读写：")

# 创建数据目录
data_dir = Path("temp_data")
data_dir.mkdir(exist_ok=True)

# 写入JSON文件
students_file = data_dir / "students.json"
students = [
    {
        "id": 1,
        "name": "张三",
        "age": 20,
        "major": "计算机科学",
        "grades": {"数学": 85, "英语": 92, "编程": 96}
    },
    {
        "id": 2,
        "name": "李四",
        "age": 21,
        "major": "软件工程",
        "grades": {"数学": 78, "英语": 88, "编程": 94}
    },
    {
        "id": 3,
        "name": "王五",
        "age": 19,
        "major": "数据科学",
        "grades": {"数学": 95, "英语": 85, "编程": 89}
    }
]

# 保存到文件
with open(students_file, 'w', encoding='utf-8') as f:
    json.dump(students, f, ensure_ascii=False, indent=2)
print(f"✅ 学生数据已保存到：{students_file}")

# 从文件读取
with open(students_file, 'r', encoding='utf-8') as f:
    loaded_students = json.load(f)

print(f"📖 从文件读取了 {len(loaded_students)} 个学生的数据")
for student in loaded_students:
    avg_grade = sum(student['grades'].values()) / len(student['grades'])
    print(f"  {student['name']} ({student['major']}) - 平均分：{avg_grade:.1f}")
print()

# 3. 复杂数据结构的JSON处理
print("3. 复杂数据结构处理：")

class Course:
    """课程类"""
    def __init__(self, code, name, credits, instructor):
        self.code = code
        self.name = name
        self.credits = credits
        self.instructor = instructor
        self.students = []
    
    def add_student(self, student_id, student_name):
        """添加学生"""
        self.students.append({"id": student_id, "name": student_name})
    
    def to_dict(self):
        """转换为字典（用于JSON序列化）"""
        return {
            "code": self.code,
            "name": self.name,
            "credits": self.credits,
            "instructor": self.instructor,
            "students": self.students,
            "student_count": len(self.students)
        }
    
    @classmethod
    def from_dict(cls, data):
        """从字典创建对象（用于JSON反序列化）"""
        course = cls(data["code"], data["name"], data["credits"], data["instructor"])
        course.students = data.get("students", [])
        return course

# 创建课程对象
python_course = Course("CS101", "Python编程基础", 3, "王教授")
python_course.add_student(1, "张三")
python_course.add_student(2, "李四")

web_course = Course("CS201", "Web开发", 4, "李教授")
web_course.add_student(2, "李四")
web_course.add_student(3, "王五")

courses = [python_course, web_course]

# 序列化复杂对象
courses_data = [course.to_dict() for course in courses]
courses_file = data_dir / "courses.json"

with open(courses_file, 'w', encoding='utf-8') as f:
    json.dump(courses_data, f, ensure_ascii=False, indent=2)
print(f"✅ 课程数据已保存到：{courses_file}")

# 反序列化复杂对象
with open(courses_file, 'r', encoding='utf-8') as f:
    loaded_courses_data = json.load(f)

loaded_courses = [Course.from_dict(data) for data in loaded_courses_data]
print(f"📖 从文件读取了 {len(loaded_courses)} 门课程")
for course in loaded_courses:
    print(f"  {course.code}: {course.name} ({course.credits}学分) - {len(course.students)}名学生")
print()

# 4. 错误处理和数据验证
print("4. 错误处理和数据验证：")

def safe_load_json(file_path):
    """安全地加载JSON文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f), None
    except FileNotFoundError:
        return None, f"文件不存在：{file_path}"
    except json.JSONDecodeError as e:
        return None, f"JSON格式错误：{e}"
    except Exception as e:
        return None, f"读取文件时发生错误：{e}"

def validate_student_data(data):
    """验证学生数据格式"""
    required_fields = ["id", "name", "age", "major"]
    
    if not isinstance(data, dict):
        return False, "数据必须是字典格式"
    
    for field in required_fields:
        if field not in data:
            return False, f"缺少必需字段：{field}"
    
    if not isinstance(data["age"], int) or data["age"] < 0:
        return False, "年龄必须是非负整数"
    
    if not isinstance(data["name"], str) or len(data["name"].strip()) == 0:
        return False, "姓名必须是非空字符串"
    
    return True, "数据格式正确"

# 测试错误处理
print("测试文件读取错误处理：")
data, error = safe_load_json("nonexistent.json")
if error:
    print(f"❌ {error}")

# 测试数据验证
print("\n测试数据验证：")
test_data = [
    {"id": 1, "name": "张三", "age": 20, "major": "计算机"},  # 正确
    {"name": "李四", "age": 21, "major": "软件"},           # 缺少id
    {"id": 2, "name": "", "age": 19, "major": "数据"},      # 姓名为空
    {"id": 3, "name": "王五", "age": -1, "major": "网络"},   # 年龄为负
]

for i, data in enumerate(test_data, 1):
    is_valid, message = validate_student_data(data)
    status = "✅" if is_valid else "❌"
    print(f"  数据{i}: {status} {message}")
print()

# 5. 配置文件管理
print("5. 配置文件管理：")

class ConfigManager:
    """配置管理器"""
    def __init__(self, config_file):
        self.config_file = Path(config_file)
        self.config = self.load_config()
    
    def load_config(self):
        """加载配置"""
        default_config = {
            "app_name": "学生管理系统",
            "version": "1.0.0",
            "database": {
                "host": "localhost",
                "port": 5432,
                "name": "students_db"
            },
            "logging": {
                "level": "INFO",
                "file": "app.log"
            },
            "features": {
                "auto_backup": True,
                "email_notifications": False
            }
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                # 合并默认配置和加载的配置
                return {**default_config, **loaded_config}
            except Exception as e:
                print(f"⚠️ 配置文件加载失败，使用默认配置：{e}")
                return default_config
        else:
            # 创建默认配置文件
            self.save_config(default_config)
            return default_config
    
    def save_config(self, config=None):
        """保存配置"""
        if config is None:
            config = self.config
        
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=2)
            print(f"✅ 配置已保存到：{self.config_file}")
        except Exception as e:
            print(f"❌ 配置保存失败：{e}")
    
    def get(self, key, default=None):
        """获取配置值（支持点号分隔的嵌套键）"""
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key, value):
        """设置配置值"""
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        self.save_config()

# 使用配置管理器
config_file = data_dir / "config.json"
config = ConfigManager(config_file)

print(f"应用名称：{config.get('app_name')}")
print(f"数据库主机：{config.get('database.host')}")
print(f"日志级别：{config.get('logging.level')}")
print(f"自动备份：{config.get('features.auto_backup')}")

# 修改配置
config.set('database.port', 3306)
config.set('features.email_notifications', True)
print("✅ 配置已更新")

# 6. 清理临时文件
print("\n6. 清理临时文件：")
import shutil
if data_dir.exists():
    shutil.rmtree(data_dir)
    print(f"🗑️ 已清理临时目录：{data_dir}")

print("\n=== JSON文件处理示例完成 ===")