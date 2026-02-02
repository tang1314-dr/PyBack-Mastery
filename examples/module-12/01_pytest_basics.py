"""
示例1：pytest基础用法

展示pytest的核心功能：
- 基本测试函数
- 断言使用
- 异常测试
- 参数化测试

运行方式：
pytest 01_pytest_basics.py -v
"""

import pytest
import math


def add(a, b):
    """加法函数"""
    return a + b


def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


def is_prime(n):
    """判断是否为质数"""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


# 基本测试
def test_add():
    """测试加法函数"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_divide():
    """测试除法函数"""
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    """测试除零异常"""
    with pytest.raises(ValueError, match="除数不能为零"):
        divide(10, 0)


# 参数化测试
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5),
])
def test_add_parametrized(a, b, expected):
    """参数化测试加法函数"""
    assert add(a, b) == expected


@pytest.mark.parametrize("n,expected", [
    (2, True),
    (3, True),
    (4, False),
    (17, True),
    (25, False),
])
def test_is_prime(n, expected):
    """参数化测试质数判断"""
    assert is_prime(n) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])