#!/usr/bin/env python3
"""
示例1：数学函数库
学习目标：掌握函数定义、参数和返回值
"""

import math

def add(a, b):
    """
    加法运算
    
    参数:
        a (float): 第一个数
        b (float): 第二个数
    
    返回:
        float: 两数之和
    """
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """
    除法运算
    
    参数:
        a (float): 被除数
        b (float): 除数
    
    返回:
        float or str: 商或错误信息
    """
    if b == 0:
        return "错误：除数不能为零"
    return a / b

def power(base, exponent):
    """
    幂运算
    
    参数:
        base (float): 底数
        exponent (float): 指数
    
    返回:
        float: base的exponent次方
    """
    return base ** exponent

def square_root(number):
    """
    平方根
    
    参数:
        number (float): 被开方数
    
    返回:
        float or str: 平方根或错误信息
    """
    if number < 0:
        return "错误：负数没有实数平方根"
    return math.sqrt(number)

def factorial(n):
    """
    计算阶乘
    
    参数:
        n (int): 非负整数
    
    返回:
        int or str: n的阶乘或错误信息
    """
    if not isinstance(n, int):
        return "错误：阶乘的参数必须是整数"
    
    if n < 0:
        return "错误：负数没有阶乘"
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def gcd(a, b):
    """
    计算最大公约数（欧几里得算法）
    
    参数:
        a (int): 第一个整数
        b (int): 第二个整数
    
    返回:
        int: 最大公约数
    """
    a, b = abs(a), abs(b)  # 取绝对值
    
    while b:
        a, b = b, a % b
    
    return a

def lcm(a, b):
    """
    计算最小公倍数
    
    参数:
        a (int): 第一个整数
        b (int): 第二个整数
    
    返回:
        int: 最小公倍数
    """
    return abs(a * b) // gcd(a, b)

def is_prime(n):
    """
    判断是否为质数
    
    参数:
        n (int): 待判断的整数
    
    返回:
        bool: 是否为质数
    """
    if n < 2:
        return False
    
    if n == 2:
        return True
    
    if n % 2 == 0:
        return False
    
    # 只需要检查到sqrt(n)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    
    return True

def fibonacci(n):
    """
    计算斐波那契数列的第n项
    
    参数:
        n (int): 项数（从0开始）
    
    返回:
        int or str: 斐波那契数或错误信息
    """
    if not isinstance(n, int) or n < 0:
        return "错误：参数必须是非负整数"
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b

def calculate_circle_area(radius):
    """
    计算圆的面积
    
    参数:
        radius (float): 半径
    
    返回:
        float or str: 面积或错误信息
    """
    if radius < 0:
        return "错误：半径不能为负数"
    
    return math.pi * radius ** 2

def calculate_circle_circumference(radius):
    """
    计算圆的周长
    
    参数:
        radius (float): 半径
    
    返回:
        float or str: 周长或错误信息
    """
    if radius < 0:
        return "错误：半径不能为负数"
    
    return 2 * math.pi * radius

def calculate_triangle_area(base, height):
    """
    计算三角形面积
    
    参数:
        base (float): 底边长
        height (float): 高
    
    返回:
        float or str: 面积或错误信息
    """
    if base < 0 or height < 0:
        return "错误：底边和高都不能为负数"
    
    return 0.5 * base * height

def calculate_rectangle_area(length, width):
    """
    计算矩形面积
    
    参数:
        length (float): 长
        width (float): 宽
    
    返回:
        float or str: 面积或错误信息
    """
    if length < 0 or width < 0:
        return "错误：长和宽都不能为负数"
    
    return length * width

def demo_basic_operations():
    """演示基本运算"""
    print("=== 基本数学运算 ===")
    
    a, b = 15, 4
    print(f"a = {a}, b = {b}")
    print(f"加法: {a} + {b} = {add(a, b)}")
    print(f"减法: {a} - {b} = {subtract(a, b)}")
    print(f"乘法: {a} × {b} = {multiply(a, b)}")
    print(f"除法: {a} ÷ {b} = {divide(a, b):.2f}")
    print(f"幂运算: {a}^{b} = {power(a, b)}")
    print(f"平方根: √{a} = {square_root(a):.2f}")

def demo_advanced_operations():
    """演示高级运算"""
    print("\n=== 高级数学运算 ===")
    
    # 阶乘
    for i in range(6):
        print(f"{i}! = {factorial(i)}")
    
    # 最大公约数和最小公倍数
    a, b = 48, 18
    print(f"\n{a}和{b}的最大公约数: {gcd(a, b)}")
    print(f"{a}和{b}的最小公倍数: {lcm(a, b)}")
    
    # 质数判断
    numbers = [2, 3, 4, 17, 25, 29]
    print(f"\n质数判断:")
    for num in numbers:
        result = "是" if is_prime(num) else "不是"
        print(f"{num} {result}质数")
    
    # 斐波那契数列
    print(f"\n斐波那契数列前10项:")
    fib_sequence = [fibonacci(i) for i in range(10)]
    print(fib_sequence)

def demo_geometry():
    """演示几何计算"""
    print("\n=== 几何计算 ===")
    
    # 圆的计算
    radius = 5
    area = calculate_circle_area(radius)
    circumference = calculate_circle_circumference(radius)
    print(f"半径为{radius}的圆:")
    print(f"  面积: {area:.2f}")
    print(f"  周长: {circumference:.2f}")
    
    # 三角形面积
    base, height = 8, 6
    triangle_area = calculate_triangle_area(base, height)
    print(f"\n底边{base}，高{height}的三角形面积: {triangle_area}")
    
    # 矩形面积
    length, width = 10, 7
    rectangle_area = calculate_rectangle_area(length, width)
    print(f"长{length}，宽{width}的矩形面积: {rectangle_area}")

def interactive_calculator():
    """交互式计算器"""
    print("\n=== 交互式数学计算器 ===")
    
    operations = {
        "1": ("加法", lambda: add(get_number("第一个数"), get_number("第二个数"))),
        "2": ("减法", lambda: subtract(get_number("被减数"), get_number("减数"))),
        "3": ("乘法", lambda: multiply(get_number("第一个数"), get_number("第二个数"))),
        "4": ("除法", lambda: divide(get_number("被除数"), get_number("除数"))),
        "5": ("幂运算", lambda: power(get_number("底数"), get_number("指数"))),
        "6": ("平方根", lambda: square_root(get_number("被开方数"))),
        "7": ("阶乘", lambda: factorial(get_integer("整数"))),
        "8": ("圆面积", lambda: calculate_circle_area(get_number("半径"))),
    }
    
    while True:
        print("\n请选择运算:")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("9. 退出")
        
        choice = input("请输入选择 (1-9): ").strip()
        
        if choice == "9":
            print("谢谢使用！")
            break
        
        if choice in operations:
            name, operation = operations[choice]
            try:
                result = operation()
                print(f"\n{name}结果: {result}")
            except Exception as e:
                print(f"计算出错: {e}")
        else:
            print("无效选择，请重试")

def get_number(prompt):
    """获取用户输入的数字"""
    while True:
        try:
            return float(input(f"请输入{prompt}: "))
        except ValueError:
            print("请输入有效的数字")

def get_integer(prompt):
    """获取用户输入的整数"""
    while True:
        try:
            return int(input(f"请输入{prompt}: "))
        except ValueError:
            print("请输入有效的整数")

def main():
    """主程序"""
    print("🧮 数学函数库演示")
    print("=" * 40)
    
    # 演示各种功能
    demo_basic_operations()
    demo_advanced_operations()
    demo_geometry()
    
    # 交互式计算器
    interactive_calculator()

if __name__ == "__main__":
    main()
