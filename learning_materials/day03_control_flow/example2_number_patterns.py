#!/usr/bin/env python3
"""
示例2：数字图案生成器
学习目标：掌握for循环和嵌套循环的使用
"""

def print_triangle(height):
    """打印数字三角形"""
    print(f"\n=== 数字三角形 (高度: {height}) ===")
    
    for i in range(1, height + 1):
        # 打印空格（居中对齐）
        spaces = " " * (height - i)
        
        # 打印数字
        numbers = ""
        for j in range(1, i + 1):
            numbers += str(j) + " "
        
        print(spaces + numbers)

def print_multiplication_table(size):
    """打印乘法表"""
    print(f"\n=== {size}x{size} 乘法表 ===")
    
    # 打印表头
    print("   ", end="")
    for i in range(1, size + 1):
        print(f"{i:4}", end="")
    print()
    print("   " + "-" * (size * 4))
    
    # 打印表格内容
    for i in range(1, size + 1):
        print(f"{i:2} |", end="")
        for j in range(1, size + 1):
            result = i * j
            print(f"{result:4}", end="")
        print()

def print_diamond(size):
    """打印钻石图案"""
    print(f"\n=== 钻石图案 (大小: {size}) ===")
    
    # 上半部分（包括中间）
    for i in range(size):
        spaces = " " * (size - i - 1)
        stars = "*" * (2 * i + 1)
        print(spaces + stars)
    
    # 下半部分
    for i in range(size - 2, -1, -1):
        spaces = " " * (size - i - 1)
        stars = "*" * (2 * i + 1)
        print(spaces + stars)

def print_number_spiral(size):
    """打印数字螺旋"""
    print(f"\n=== 数字螺旋 ({size}x{size}) ===")
    
    # 创建二维数组
    matrix = [[0 for _ in range(size)] for _ in range(size)]
    
    # 填充螺旋数字
    num = 1
    top, bottom = 0, size - 1
    left, right = 0, size - 1
    
    while top <= bottom and left <= right:
        # 从左到右填充上行
        for col in range(left, right + 1):
            matrix[top][col] = num
            num += 1
        top += 1
        
        # 从上到下填充右列
        for row in range(top, bottom + 1):
            matrix[row][right] = num
            num += 1
        right -= 1
        
        # 从右到左填充下行
        if top <= bottom:
            for col in range(right, left - 1, -1):
                matrix[bottom][col] = num
                num += 1
            bottom -= 1
        
        # 从下到上填充左列
        if left <= right:
            for row in range(bottom, top - 1, -1):
                matrix[row][left] = num
                num += 1
            left += 1
    
    # 打印矩阵
    for row in matrix:
        for num in row:
            print(f"{num:3}", end=" ")
        print()

def find_prime_numbers(limit):
    """找出指定范围内的质数"""
    print(f"\n=== 质数查找 (1-{limit}) ===")
    
    primes = []
    
    for num in range(2, limit + 1):
        is_prime = True
        
        # 检查是否为质数
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        
        if is_prime:
            primes.append(num)
    
    print(f"质数列表: {primes}")
    print(f"共找到 {len(primes)} 个质数")
    
    # 分析质数分布
    if len(primes) > 0:
        print(f"最小质数: {min(primes)}")
        print(f"最大质数: {max(primes)}")
        print(f"质数密度: {len(primes)/limit*100:.1f}%")

def interactive_pattern_generator():
    """交互式图案生成器"""
    print("\n=== 交互式图案生成器 ===")
    
    while True:
        print("\n请选择要生成的图案：")
        print("1. 数字三角形")
        print("2. 乘法表")
        print("3. 钻石图案")
        print("4. 数字螺旋")
        print("5. 质数查找")
        print("6. 退出")
        
        try:
            choice = int(input("请输入选择 (1-6): "))
            
            if choice == 1:
                height = int(input("请输入三角形高度: "))
                if height > 0:
                    print_triangle(height)
                else:
                    print("高度必须大于0")
            
            elif choice == 2:
                size = int(input("请输入乘法表大小: "))
                if 1 <= size <= 12:
                    print_multiplication_table(size)
                else:
                    print("大小必须在1-12之间")
            
            elif choice == 3:
                size = int(input("请输入钻石大小: "))
                if size > 0:
                    print_diamond(size)
                else:
                    print("大小必须大于0")
            
            elif choice == 4:
                size = int(input("请输入螺旋大小: "))
                if 1 <= size <= 10:
                    print_number_spiral(size)
                else:
                    print("大小必须在1-10之间")
            
            elif choice == 5:
                limit = int(input("请输入查找范围: "))
                if limit >= 2:
                    find_prime_numbers(limit)
                else:
                    print("范围必须大于等于2")
            
            elif choice == 6:
                print("谢谢使用！再见！")
                break
            
            else:
                print("无效选择，请重试")
        
        except ValueError:
            print("请输入有效的数字")
        except KeyboardInterrupt:
            print("\n程序被中断，再见！")
            break

def main():
    """主程序"""
    print("🎨 数字图案生成器")
    print("=" * 40)
    
    # 演示各种图案
    print_triangle(5)
    print_multiplication_table(5)
    print_diamond(4)
    print_number_spiral(4)
    find_prime_numbers(30)
    
    # 交互式生成器
    interactive_pattern_generator()

if __name__ == "__main__":
    main()