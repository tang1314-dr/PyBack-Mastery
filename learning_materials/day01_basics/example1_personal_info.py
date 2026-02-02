#!/usr/bin/env python3
"""
示例1：个人信息展示

这个程序展示如何使用变量存储和显示个人信息
"""

# 定义变量
name = "小明"
age = 25
height = 1.75
is_student = True
city = "北京"

# 打印信息
print("=" * 40)
print("个人信息卡片")
print("=" * 40)
print(f"姓名: {name}")
print(f"年龄: {age}岁")
print(f"身高: {height}米")
print(f"城市: {city}")
print(f"是否学生: {'是' if is_student else '否'}")
print("=" * 40)

# 尝试修改变量
print("\n一年后...")
age = age + 1
is_student = False

print("=" * 40)
print("更新后的信息")
print("=" * 40)
print(f"姓名: {name}")
print(f"年龄: {age}岁")
print(f"身高: {height}米")
print(f"城市: {city}")
print(f"是否学生: {'是' if is_student else '否'}")
print("=" * 40)
