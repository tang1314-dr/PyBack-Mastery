#!/usr/bin/env python3
"""
示例3：用户输入

这个程序展示如何获取用户输入并处理
"""

print("=" * 40)
print("个人信息收集器")
print("=" * 40)

# 获取用户输入
name = input("请输入你的名字: ")
age = input("请输入你的年龄: ")
city = input("请输入你的城市: ")
hobby = input("请输入你的爱好: ")

# 显示收集到的信息
print("\n" + "=" * 40)
print("你的信息")
print("=" * 40)
print(f"姓名: {name}")
print(f"年龄: {age}岁")
print(f"城市: {city}")
print(f"爱好: {hobby}")
print("=" * 40)

# 生成个人简介
intro = f"大家好！我叫{name}，今年{age}岁，来自{city}。我喜欢{hobby}。"
print("\n个人简介:")
print(intro)
