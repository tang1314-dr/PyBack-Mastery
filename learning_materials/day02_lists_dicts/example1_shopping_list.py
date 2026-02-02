#!/usr/bin/env python3
"""
示例1：购物清单管理

这个程序展示如何使用列表管理购物清单
"""

# 创建购物清单
shopping_list = ["苹果", "牛奶", "面包"]

print("=" * 50)
print("购物清单管理系统")
print("=" * 50)

# 显示初始清单
print(f"\n📝 当前清单（共 {len(shopping_list)} 项）:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")

# 添加商品
print("\n➕ 添加商品...")
shopping_list.append("鸡蛋")
shopping_list.append("香蕉")
shopping_list.insert(1, "酸奶")  # 在第2个位置插入

print(f"\n📝 更新后的清单（共 {len(shopping_list)} 项）:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")

# 删除商品
print("\n➖ 删除商品...")
if "面包" in shopping_list:
    shopping_list.remove("面包")
    print("  已删除: 面包")

print(f"\n📝 最终清单（共 {len(shopping_list)} 项）:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")

# 检查商品是否在清单中
print("\n🔍 查找商品:")
items_to_check = ["牛奶", "可乐", "鸡蛋"]
for item in items_to_check:
    if item in shopping_list:
        print(f"  ✓ {item} 在清单中")
    else:
        print(f"  ✗ {item} 不在清单中")

# 排序清单
shopping_list.sort()
print(f"\n📝 排序后的清单:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")

print("\n" + "=" * 50)
