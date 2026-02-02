#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例3：异常处理和错误管理

这个程序展示如何正确处理异常，实现健壮的错误管理机制
学习目标：
- 掌握try/except/finally语句的使用
- 理解不同类型的异常
- 学会自定义异常类
- 掌握异常处理的最佳实践
"""

import os
import json
import logging
from pathlib import Path
import time
import random

print("=== 异常处理和错误管理示例 ===\n")

# 1. 基本异常处理
print("1. 基本异常处理：")

def safe_divide(a, b):
    """安全的除法运算"""
    try:
        result = a / b
        print(f"✅ {a} ÷ {b} = {result}")
        return result
    except ZeroDivisionError:
        print(f"❌ 错误：不能除以零")
        return None
    except TypeError as e:
        print(f"❌ 类型错误：{e}")
        return None

# 测试除法
safe_divide(10, 2)
safe_divide(10, 0)
safe_divide(10, "2")
print()

print("\n=== 异常处理和错误管理示例完成 ===")
