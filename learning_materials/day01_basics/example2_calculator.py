#!/usr/bin/env python3
"""
示例2：简单计算器

这个程序展示如何进行基本的数学运算
"""

# 定义两个数字
num1 = 10
num2 = 5

print("=" * 40)
print("简单计算器")
print("=" * 40)
print(f"第一个数字: {num1}")
print(f"第二个数字: {num2}")
print()

# 基本运算
print("基本运算:")
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print()

# 高级运算
print("高级运算:")
print(f"{num1} ** {num2} = {num1 ** num2} (幂运算)")
print(f"{num1} // {num2} = {num1 // num2} (整除)")
print(f"{num1} % {num2} = {num1 % num2} (取余)")
print("=" * 40)

# 更多示例
print("\n更多示例:")
print(f"圆周率 π ≈ {3.14159}")
print(f"半径为5的圆面积 = {3.14159 * 5 ** 2:.2f}")
print(f"2的10次方 = {2 ** 10}")
