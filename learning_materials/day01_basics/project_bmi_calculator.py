#!/usr/bin/env python3
"""
今天的项目：BMI计算器

BMI（身体质量指数）= 体重(kg) / 身高(m)²

BMI标准：
- < 18.5: 偏瘦
- 18.5-24.9: 正常
- 25-29.9: 偏胖
- >= 30: 肥胖
"""

print("=" * 50)
print("BMI计算器")
print("=" * 50)

# 获取用户输入
print("\n请输入你的身体数据：")
height = float(input("身高（米，例如1.75）: "))
weight = float(input("体重（公斤，例如70）: "))

# 计算BMI
bmi = weight / (height ** 2)

# 显示结果
print("\n" + "=" * 50)
print("计算结果")
print("=" * 50)
print(f"身高: {height}米")
print(f"体重: {weight}公斤")
print(f"BMI: {bmi:.2f}")
print()

# 显示BMI标准（明天学习if语句后可以自动判断）
print("BMI标准参考：")
print("  < 18.5    : 偏瘦")
print("  18.5-24.9 : 正常 ✓")
print("  25-29.9   : 偏胖")
print("  >= 30     : 肥胖")
print("=" * 50)

# 提示
print("\n💡 提示：明天学习if语句后，我们可以让程序自动判断健康状态！")
