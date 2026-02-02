#!/usr/bin/env python3
"""
第4天项目：多功能计算器
学习目标：综合运用函数、参数、返回值和模块化编程
"""

import math
import json
import os
from datetime import datetime

class Calculator:
    """多功能计算器类"""
    
    def __init__(self):
        self.history_file = "calculator_history.json"
        self.history = self.load_history()
    
    def load_history(self):
        """加载计算历史"""
        if os.path.exists(self.history_file):
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return []
    
    def save_history(self):
        """保存计算历史"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2, ensure_ascii=False)
        except:
            print("⚠️ 无法保存历史记录")
    
    def add_to_history(self, operation, result):
        """添加到历史记录"""
        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operation": operation,
            "result": result
        }
        self.history.append(record)
        
        # 只保留最近100条记录
        if len(self.history) > 100:
            self.history = self.history[-100:]
    
    # 基本数学运算
    def add(self, a, b):
        """加法"""
        result = a + b
        self.add_to_history(f"{a} + {b}", result)
        return result
    
    def subtract(self, a, b):
        """减法"""
        result = a - b
        self.add_to_history(f"{a} - {b}", result)
        return result
    
    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self.add_to_history(f"{a} × {b}", result)
        return result
    
    def divide(self, a, b):
        """除法"""
        if b == 0:
            raise ValueError("除数不能为零")
        result = a / b
        self.add_to_history(f"{a} ÷ {b}", result)
        return result
    
    def power(self, base, exponent):
        """幂运算"""
        result = base ** exponent
        self.add_to_history(f"{base}^{exponent}", result)
        return result
    
    def square_root(self, number):
        """平方根"""
        if number < 0:
            raise ValueError("负数没有实数平方根")
        result = math.sqrt(number)
        self.add_to_history(f"√{number}", result)
        return result
    
    def factorial(self, n):
        """阶乘"""
        if not isinstance(n, int) or n < 0:
            raise ValueError("阶乘的参数必须是非负整数")
        
        if n <= 1:
            result = 1
        else:
            result = math.factorial(n)
        
        self.add_to_history(f"{n}!", result)
        return result
    
    # 三角函数
    def sin(self, angle, unit="degree"):
        """正弦函数"""
        if unit == "degree":
            angle_rad = math.radians(angle)
        else:
            angle_rad = angle
        
        result = math.sin(angle_rad)
        self.add_to_history(f"sin({angle}°)", result)
        return result
    
    def cos(self, angle, unit="degree"):
        """余弦函数"""
        if unit == "degree":
            angle_rad = math.radians(angle)
        else:
            angle_rad = angle
        
        result = math.cos(angle_rad)
        self.add_to_history(f"cos({angle}°)", result)
        return result
    
    def tan(self, angle, unit="degree"):
        """正切函数"""
        if unit == "degree":
            angle_rad = math.radians(angle)
        else:
            angle_rad = angle
        
        result = math.tan(angle_rad)
        self.add_to_history(f"tan({angle}°)", result)
        return result
    
    # 对数函数
    def log(self, number, base=10):
        """对数函数"""
        if number <= 0:
            raise ValueError("对数的真数必须大于0")
        if base <= 0 or base == 1:
            raise ValueError("对数的底数必须大于0且不等于1")
        
        result = math.log(number, base)
        if base == 10:
            self.add_to_history(f"log({number})", result)
        else:
            self.add_to_history(f"log_{base}({number})", result)
        return result
    
    def ln(self, number):
        """自然对数"""
        if number <= 0:
            raise ValueError("对数的真数必须大于0")
        
        result = math.log(number)
        self.add_to_history(f"ln({number})", result)
        return result
    
    # 单位转换
    def celsius_to_fahrenheit(self, celsius):
        """摄氏度转华氏度"""
        result = celsius * 9/5 + 32
        self.add_to_history(f"{celsius}°C → °F", result)
        return result
    
    def fahrenheit_to_celsius(self, fahrenheit):
        """华氏度转摄氏度"""
        result = (fahrenheit - 32) * 5/9
        self.add_to_history(f"{fahrenheit}°F → °C", result)
        return result
    
    def meters_to_feet(self, meters):
        """米转英尺"""
        result = meters * 3.28084
        self.add_to_history(f"{meters}m → ft", result)
        return result
    
    def feet_to_meters(self, feet):
        """英尺转米"""
        result = feet / 3.28084
        self.add_to_history(f"{feet}ft → m", result)
        return result
    
    def kg_to_pounds(self, kg):
        """千克转磅"""
        result = kg * 2.20462
        self.add_to_history(f"{kg}kg → lbs", result)
        return result
    
    def pounds_to_kg(self, pounds):
        """磅转千克"""
        result = pounds / 2.20462
        self.add_to_history(f"{pounds}lbs → kg", result)
        return result
    
    # 几何计算
    def circle_area(self, radius):
        """圆面积"""
        if radius < 0:
            raise ValueError("半径不能为负数")
        result = math.pi * radius ** 2
        self.add_to_history(f"圆面积(r={radius})", result)
        return result
    
    def circle_circumference(self, radius):
        """圆周长"""
        if radius < 0:
            raise ValueError("半径不能为负数")
        result = 2 * math.pi * radius
        self.add_to_history(f"圆周长(r={radius})", result)
        return result
    
    def rectangle_area(self, length, width):
        """矩形面积"""
        if length < 0 or width < 0:
            raise ValueError("长度和宽度不能为负数")
        result = length * width
        self.add_to_history(f"矩形面积({length}×{width})", result)
        return result
    
    def triangle_area(self, base, height):
        """三角形面积"""
        if base < 0 or height < 0:
            raise ValueError("底边和高不能为负数")
        result = 0.5 * base * height
        self.add_to_history(f"三角形面积(底{base},高{height})", result)
        return result
    
    # 统计函数
    def mean(self, numbers):
        """平均值"""
        if not numbers:
            raise ValueError("数据不能为空")
        result = sum(numbers) / len(numbers)
        self.add_to_history(f"平均值({len(numbers)}个数)", result)
        return result
    
    def median(self, numbers):
        """中位数"""
        if not numbers:
            raise ValueError("数据不能为空")
        
        sorted_numbers = sorted(numbers)
        n = len(sorted_numbers)
        
        if n % 2 == 0:
            result = (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
        else:
            result = sorted_numbers[n//2]
        
        self.add_to_history(f"中位数({len(numbers)}个数)", result)
        return result
    
    def standard_deviation(self, numbers):
        """标准差"""
        if not numbers:
            raise ValueError("数据不能为空")
        
        mean_val = self.mean(numbers)
        variance = sum((x - mean_val) ** 2 for x in numbers) / len(numbers)
        result = math.sqrt(variance)
        self.add_to_history(f"标准差({len(numbers)}个数)", result)
        return result

def get_number(prompt):
    """获取用户输入的数字"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("❌ 请输入有效的数字")

def get_numbers(prompt):
    """获取用户输入的数字列表"""
    while True:
        try:
            input_str = input(prompt)
            numbers = [float(x.strip()) for x in input_str.split(',')]
            return numbers
        except ValueError:
            print("❌ 请输入有效的数字，用逗号分隔")

def basic_operations_menu(calc):
    """基本运算菜单"""
    operations = {
        "1": ("加法", lambda: calc.add(get_number("第一个数: "), get_number("第二个数: "))),
        "2": ("减法", lambda: calc.subtract(get_number("被减数: "), get_number("减数: "))),
        "3": ("乘法", lambda: calc.multiply(get_number("第一个数: "), get_number("第二个数: "))),
        "4": ("除法", lambda: calc.divide(get_number("被除数: "), get_number("除数: "))),
        "5": ("幂运算", lambda: calc.power(get_number("底数: "), get_number("指数: "))),
        "6": ("平方根", lambda: calc.square_root(get_number("被开方数: "))),
        "7": ("阶乘", lambda: calc.factorial(int(get_number("整数: ")))),
    }
    
    while True:
        print("\n=== 基本运算 ===")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("8. 返回主菜单")
        
        choice = input("请选择 (1-8): ").strip()
        
        if choice == "8":
            break
        
        if choice in operations:
            name, operation = operations[choice]
            try:
                result = operation()
                print(f"\n{name}结果: {result}")
            except Exception as e:
                print(f"❌ 计算错误: {e}")
        else:
            print("❌ 无效选择")

def trigonometry_menu(calc):
    """三角函数菜单"""
    functions = {
        "1": ("正弦", lambda: calc.sin(get_number("角度(度): "))),
        "2": ("余弦", lambda: calc.cos(get_number("角度(度): "))),
        "3": ("正切", lambda: calc.tan(get_number("角度(度): "))),
        "4": ("常用对数", lambda: calc.log(get_number("真数: "))),
        "5": ("自然对数", lambda: calc.ln(get_number("真数: "))),
    }
    
    while True:
        print("\n=== 三角函数和对数 ===")
        for key, (name, _) in functions.items():
            print(f"{key}. {name}")
        print("6. 返回主菜单")
        
        choice = input("请选择 (1-6): ").strip()
        
        if choice == "6":
            break
        
        if choice in functions:
            name, operation = functions[choice]
            try:
                result = operation()
                print(f"\n{name}结果: {result:.6f}")
            except Exception as e:
                print(f"❌ 计算错误: {e}")
        else:
            print("❌ 无效选择")

def unit_conversion_menu(calc):
    """单位转换菜单"""
    conversions = {
        "1": ("摄氏度→华氏度", lambda: calc.celsius_to_fahrenheit(get_number("摄氏度: "))),
        "2": ("华氏度→摄氏度", lambda: calc.fahrenheit_to_celsius(get_number("华氏度: "))),
        "3": ("米→英尺", lambda: calc.meters_to_feet(get_number("米: "))),
        "4": ("英尺→米", lambda: calc.feet_to_meters(get_number("英尺: "))),
        "5": ("千克→磅", lambda: calc.kg_to_pounds(get_number("千克: "))),
        "6": ("磅→千克", lambda: calc.pounds_to_kg(get_number("磅: "))),
    }
    
    while True:
        print("\n=== 单位转换 ===")
        for key, (name, _) in conversions.items():
            print(f"{key}. {name}")
        print("7. 返回主菜单")
        
        choice = input("请选择 (1-7): ").strip()
        
        if choice == "7":
            break
        
        if choice in conversions:
            name, operation = conversions[choice]
            try:
                result = operation()
                print(f"\n{name}结果: {result:.4f}")
            except Exception as e:
                print(f"❌ 转换错误: {e}")
        else:
            print("❌ 无效选择")

def geometry_menu(calc):
    """几何计算菜单"""
    calculations = {
        "1": ("圆面积", lambda: calc.circle_area(get_number("半径: "))),
        "2": ("圆周长", lambda: calc.circle_circumference(get_number("半径: "))),
        "3": ("矩形面积", lambda: calc.rectangle_area(get_number("长: "), get_number("宽: "))),
        "4": ("三角形面积", lambda: calc.triangle_area(get_number("底边: "), get_number("高: "))),
    }
    
    while True:
        print("\n=== 几何计算 ===")
        for key, (name, _) in calculations.items():
            print(f"{key}. {name}")
        print("5. 返回主菜单")
        
        choice = input("请选择 (1-5): ").strip()
        
        if choice == "5":
            break
        
        if choice in calculations:
            name, operation = calculations[choice]
            try:
                result = operation()
                print(f"\n{name}结果: {result:.4f}")
            except Exception as e:
                print(f"❌ 计算错误: {e}")
        else:
            print("❌ 无效选择")

def statistics_menu(calc):
    """统计计算菜单"""
    while True:
        print("\n=== 统计计算 ===")
        print("1. 平均值")
        print("2. 中位数")
        print("3. 标准差")
        print("4. 返回主菜单")
        
        choice = input("请选择 (1-4): ").strip()
        
        if choice == "4":
            break
        
        if choice in ["1", "2", "3"]:
            try:
                numbers = get_numbers("请输入数字（用逗号分隔）: ")
                
                if choice == "1":
                    result = calc.mean(numbers)
                    print(f"\n平均值: {result:.4f}")
                elif choice == "2":
                    result = calc.median(numbers)
                    print(f"\n中位数: {result:.4f}")
                elif choice == "3":
                    result = calc.standard_deviation(numbers)
                    print(f"\n标准差: {result:.4f}")
            
            except Exception as e:
                print(f"❌ 计算错误: {e}")
        else:
            print("❌ 无效选择")

def show_history(calc):
    """显示计算历史"""
    print("\n=== 计算历史 ===")
    
    if not calc.history:
        print("暂无历史记录")
        return
    
    # 显示最近20条记录
    recent_history = calc.history[-20:]
    
    for i, record in enumerate(recent_history, 1):
        timestamp = record["timestamp"]
        operation = record["operation"]
        result = record["result"]
        
        if isinstance(result, float):
            result_str = f"{result:.6f}".rstrip('0').rstrip('.')
        else:
            result_str = str(result)
        
        print(f"{i:2d}. [{timestamp}] {operation} = {result_str}")
    
    if len(calc.history) > 20:
        print(f"\n... 还有 {len(calc.history) - 20} 条更早的记录")

def clear_history(calc):
    """清空历史记录"""
    confirm = input("确定要清空所有历史记录吗？(yes/no): ").lower()
    if confirm in ['yes', 'y', '是']:
        calc.history = []
        calc.save_history()
        print("✅ 历史记录已清空")
    else:
        print("❌ 取消清空")

def main():
    """主程序"""
    calc = Calculator()
    
    print("🧮 多功能计算器")
    print("=" * 50)
    print("欢迎使用多功能计算器！")
    
    while True:
        print("\n" + "=" * 30)
        print("主菜单:")
        print("1. 基本运算")
        print("2. 三角函数和对数")
        print("3. 单位转换")
        print("4. 几何计算")
        print("5. 统计计算")
        print("6. 查看历史记录")
        print("7. 清空历史记录")
        print("8. 退出")
        
        choice = input("请选择 (1-8): ").strip()
        
        try:
            if choice == "1":
                basic_operations_menu(calc)
            elif choice == "2":
                trigonometry_menu(calc)
            elif choice == "3":
                unit_conversion_menu(calc)
            elif choice == "4":
                geometry_menu(calc)
            elif choice == "5":
                statistics_menu(calc)
            elif choice == "6":
                show_history(calc)
            elif choice == "7":
                clear_history(calc)
            elif choice == "8":
                print("谢谢使用！再见！👋")
                calc.save_history()
                break
            else:
                print("❌ 无效选择，请重试")
        
        except KeyboardInterrupt:
            print("\n\n程序被中断，正在保存数据...")
            calc.save_history()
            print("再见！👋")
            break
        except Exception as e:
            print(f"❌ 程序错误: {e}")

if __name__ == "__main__":
    main()
