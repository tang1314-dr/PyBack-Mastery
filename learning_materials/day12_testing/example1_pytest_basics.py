"""
示例1：pytest基础用法

本示例展示pytest的基本功能：
- 基本测试函数
- 断言使用
- 异常测试
- 测试类组织

运行方式：
pytest example1_pytest_basics.py -v
"""

import pytest
import math


# 被测试的函数
def add(a, b):
    """加法函数"""
    return a + b


def subtract(a, b):
    """减法函数"""
    return a - b


def multiply(a, b):
    """乘法函数"""
    return a * b


def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b


def calculate_circle_area(radius):
    """计算圆的面积"""
    if radius < 0:
        raise ValueError("半径不能为负数")
    return math.pi * radius ** 2


def is_even(number):
    """判断是否为偶数"""
    return number % 2 == 0


def factorial(n):
    """计算阶乘"""
    if n < 0:
        raise ValueError("阶乘的参数不能为负数")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# 基本测试函数
def test_add():
    """测试加法函数"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
    assert add(1.5, 2.5) == 4.0


def test_subtract():
    """测试减法函数"""
    assert subtract(5, 3) == 2
    assert subtract(0, 0) == 0
    assert subtract(-1, -1) == 0
    assert subtract(10, 15) == -5


def test_multiply():
    """测试乘法函数"""
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0
    assert multiply(-2, 3) == -6
    assert multiply(2.5, 4) == 10.0


def test_divide():
    """测试除法函数"""
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5
    assert divide(-8, 4) == -2
    assert divide(0, 5) == 0


def test_divide_by_zero():
    """测试除零异常"""
    with pytest.raises(ValueError, match="除数不能为零"):
        divide(10, 0)
    
    with pytest.raises(ValueError):
        divide(-5, 0)


def test_calculate_circle_area():
    """测试圆面积计算"""
    # 测试正常情况
    area = calculate_circle_area(1)
    assert abs(area - math.pi) < 0.0001
    
    area = calculate_circle_area(2)
    expected = math.pi * 4
    assert abs(area - expected) < 0.0001
    
    # 测试边界情况
    assert calculate_circle_area(0) == 0


def test_calculate_circle_area_negative_radius():
    """测试负半径异常"""
    with pytest.raises(ValueError, match="半径不能为负数"):
        calculate_circle_area(-1)


def test_is_even():
    """测试偶数判断"""
    assert is_even(2) is True
    assert is_even(4) is True
    assert is_even(0) is True
    assert is_even(1) is False
    assert is_even(3) is False
    assert is_even(-2) is True
    assert is_even(-1) is False


def test_factorial():
    """测试阶乘计算"""
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120


def test_factorial_negative():
    """测试负数阶乘异常"""
    with pytest.raises(ValueError, match="阶乘的参数不能为负数"):
        factorial(-1)


# 使用测试类组织相关测试
class TestMathOperations:
    """数学运算测试类"""
    
    def test_basic_operations(self):
        """测试基本运算"""
        assert add(1, 2) == 3
        assert subtract(5, 2) == 3
        assert multiply(3, 4) == 12
        assert divide(8, 2) == 4
    
    def test_operations_with_zero(self):
        """测试与零的运算"""
        assert add(5, 0) == 5
        assert subtract(5, 0) == 5
        assert multiply(5, 0) == 0
        assert divide(0, 5) == 0
    
    def test_operations_with_negative_numbers(self):
        """测试负数运算"""
        assert add(-1, -2) == -3
        assert subtract(-1, -2) == 1
        assert multiply(-2, 3) == -6
        assert divide(-8, 2) == -4


class TestCircleCalculations:
    """圆形计算测试类"""
    
    def test_small_circles(self):
        """测试小圆"""
        area = calculate_circle_area(0.5)
        expected = math.pi * 0.25
        assert abs(area - expected) < 0.0001
    
    def test_large_circles(self):
        """测试大圆"""
        area = calculate_circle_area(10)
        expected = math.pi * 100
        assert abs(area - expected) < 0.0001
    
    def test_unit_circle(self):
        """测试单位圆"""
        area = calculate_circle_area(1)
        assert abs(area - math.pi) < 0.0001


# 参数化测试示例
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5),
    (2.5, 1.5, 4.0),
])
def test_add_parametrized(a, b, expected):
    """参数化测试加法函数"""
    assert add(a, b) == expected


@pytest.mark.parametrize("number,expected", [
    (0, True),
    (1, False),
    (2, True),
    (3, False),
    (4, True),
    (-2, True),
    (-1, False),
])
def test_is_even_parametrized(number, expected):
    """参数化测试偶数判断"""
    assert is_even(number) == expected


@pytest.mark.parametrize("n,expected", [
    (0, 1),
    (1, 1),
    (2, 2),
    (3, 6),
    (4, 24),
    (5, 120),
])
def test_factorial_parametrized(n, expected):
    """参数化测试阶乘计算"""
    assert factorial(n) == expected


# 标记测试
@pytest.mark.slow
def test_large_factorial():
    """测试大数阶乘（标记为慢速测试）"""
    result = factorial(10)
    assert result == 3628800


@pytest.mark.skip(reason="功能尚未实现")
def test_future_feature():
    """跳过的测试"""
    pass


@pytest.mark.xfail(reason="已知的bug")
def test_known_bug():
    """预期失败的测试"""
    assert divide(1, 3) == 0.33333333  # 这会失败，但被标记为预期失败


if __name__ == "__main__":
    # 直接运行此文件时执行测试
    pytest.main([__file__, "-v"])