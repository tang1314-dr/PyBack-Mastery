# 第4天：函数

## 🎯 今天的学习目标

学完今天的内容，你将能够：
- ✅ 理解函数的概念和作用
- ✅ 学会定义和调用函数
- ✅ 掌握函数参数的使用
- ✅ 理解返回值的概念
- ✅ 掌握函数的作用域
- ✅ 学会编写函数文档

**预计学习时间：** 2-3小时

---

## 📖 理论知识

### 1. 什么是函数？

函数是一段可重复使用的代码块，它接收输入（参数），执行特定任务，并可能返回结果。

**为什么要使用函数？**
- 🔄 **代码重用**：避免重复写相同的代码
- 📦 **模块化**：将复杂问题分解为小问题
- 🧹 **易于维护**：修改功能只需改一个地方
- 🐛 **易于调试**：可以单独测试每个函数
- 📖 **提高可读性**：函数名可以说明代码的作用

### 2. 定义函数

#### 基本语法
```python
def function_name(parameters):
    """函数文档字符串（可选）"""
    # 函数体
    return result  # 可选
```

#### 简单函数示例
```python
def greet():
    """打招呼函数"""
    print("Hello, World!")

# 调用函数
greet()  # 输出：Hello, World!
```

#### 带参数的函数
```python
def greet_person(name):
    """向指定的人打招呼"""
    print(f"Hello, {name}!")

# 调用函数
greet_person("小明")  # 输出：Hello, 小明!
greet_person("小红")  # 输出：Hello, 小红!
```

#### 带返回值的函数
```python
def add_numbers(a, b):
    """计算两个数的和"""
    result = a + b
    return result

# 调用函数并获取返回值
sum_result = add_numbers(5, 3)
print(sum_result)  # 输出：8
```

### 3. 函数参数

#### 位置参数
```python
def introduce(name, age, city):
    """自我介绍"""
    print(f"我叫{name}，今年{age}岁，来自{city}")

# 按位置传递参数
introduce("小明", 25, "北京")
```

#### 关键字参数
```python
def introduce(name, age, city):
    """自我介绍"""
    print(f"我叫{name}，今年{age}岁，来自{city}")

# 使用关键字参数（可以改变顺序）
introduce(city="上海", name="小红", age=23)
introduce(name="小李", age=30, city="广州")
```

#### 默认参数
```python
def greet(name, greeting="Hello"):
    """打招呼，可以自定义问候语"""
    print(f"{greeting}, {name}!")

# 使用默认参数
greet("小明")  # 输出：Hello, 小明!

# 覆盖默认参数
greet("小红", "Hi")  # 输出：Hi, 小红!
```

#### 可变参数
```python
# *args：接收任意数量的位置参数
def sum_all(*numbers):
    """计算所有数字的和"""
    total = 0
    for num in numbers:
        total += num
    return total

print(sum_all(1, 2, 3))        # 输出：6
print(sum_all(1, 2, 3, 4, 5))  # 输出：15

# **kwargs：接收任意数量的关键字参数
def print_info(**info):
    """打印所有信息"""
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="小明", age=25, city="北京")
```

### 4. 返回值

#### 单个返回值
```python
def square(x):
    """计算平方"""
    return x * x

result = square(5)
print(result)  # 输出：25
```

#### 多个返回值
```python
def get_name_age():
    """获取姓名和年龄"""
    name = "小明"
    age = 25
    return name, age  # 返回元组

# 接收多个返回值
person_name, person_age = get_name_age()
print(f"姓名：{person_name}，年龄：{person_age}")
```

#### 条件返回
```python
def divide(a, b):
    """安全除法"""
    if b == 0:
        return None  # 除数为0时返回None
    return a / b

result1 = divide(10, 2)  # 5.0
result2 = divide(10, 0)  # None
```

### 5. 作用域

#### 局部变量
```python
def my_function():
    x = 10  # 局部变量
    print(f"函数内部：x = {x}")

my_function()
# print(x)  # 错误！x在函数外部不存在
```

#### 全局变量
```python
x = 100  # 全局变量

def my_function():
    print(f"函数内部：x = {x}")  # 可以访问全局变量

my_function()  # 输出：函数内部：x = 100
print(f"函数外部：x = {x}")  # 输出：函数外部：x = 100
```

#### 修改全局变量
```python
count = 0  # 全局变量

def increment():
    global count  # 声明使用全局变量
    count += 1

print(f"初始值：{count}")  # 0
increment()
print(f"调用后：{count}")  # 1
```

### 6. 函数文档

#### 文档字符串（docstring）
```python
def calculate_area(length, width):
    """
    计算矩形面积
    
    参数:
        length (float): 长度
        width (float): 宽度
    
    返回:
        float: 矩形面积
    
    示例:
        >>> calculate_area(5, 3)
        15
    """
    return length * width

# 查看函数文档
print(calculate_area.__doc__)
help(calculate_area)
```

---

## 💻 代码示例

### 示例1：数学计算函数库
```python
def add(a, b):
    """加法"""
    return a + b

def subtract(a, b):
    """减法"""
    return a - b

def multiply(a, b):
    """乘法"""
    return a * b

def divide(a, b):
    """除法"""
    if b == 0:
        return "错误：除数不能为零"
    return a / b

def power(base, exponent):
    """幂运算"""
    return base ** exponent

def factorial(n):
    """计算阶乘"""
    if n < 0:
        return "错误：负数没有阶乘"
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# 测试函数
print("=== 数学计算函数库 ===")
print(f"5 + 3 = {add(5, 3)}")
print(f"5 - 3 = {subtract(5, 3)}")
print(f"5 × 3 = {multiply(5, 3)}")
print(f"5 ÷ 3 = {divide(5, 3):.2f}")
print(f"5^3 = {power(5, 3)}")
print(f"5! = {factorial(5)}")
```

### 示例2：字符串处理函数
```python
def count_words(text):
    """统计文本中的单词数量"""
    words = text.split()
    return len(words)

def count_characters(text, include_spaces=False):
    """统计字符数量"""
    if include_spaces:
        return len(text)
    else:
        return len(text.replace(" ", ""))

def reverse_text(text):
    """反转文本"""
    return text[::-1]

def capitalize_words(text):
    """将每个单词的首字母大写"""
    return text.title()

def remove_duplicates(text):
    """移除重复的字符"""
    seen = set()
    result = ""
    for char in text:
        if char not in seen:
            seen.add(char)
            result += char
    return result

# 测试函数
text = "hello world python programming"
print("=== 字符串处理函数 ===")
print(f"原文本: {text}")
print(f"单词数量: {count_words(text)}")
print(f"字符数量(不含空格): {count_characters(text)}")
print(f"字符数量(含空格): {count_characters(text, True)}")
print(f"反转文本: {reverse_text(text)}")
print(f"首字母大写: {capitalize_words(text)}")
print(f"移除重复字符: {remove_duplicates(text)}")
```

### 示例3：数据处理函数
```python
def find_max(numbers):
    """找出列表中的最大值"""
    if not numbers:
        return None
    
    max_value = numbers[0]
    for num in numbers:
        if num > max_value:
            max_value = num
    return max_value

def find_min(numbers):
    """找出列表中的最小值"""
    if not numbers:
        return None
    
    min_value = numbers[0]
    for num in numbers:
        if num < min_value:
            min_value = num
    return min_value

def calculate_average(numbers):
    """计算平均值"""
    if not numbers:
        return None
    return sum(numbers) / len(numbers)

def filter_even(numbers):
    """筛选偶数"""
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers

def filter_odd(numbers):
    """筛选奇数"""
    odd_numbers = []
    for num in numbers:
        if num % 2 != 0:
            odd_numbers.append(num)
    return odd_numbers

# 测试函数
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print("=== 数据处理函数 ===")
print(f"数据: {numbers}")
print(f"最大值: {find_max(numbers)}")
print(f"最小值: {find_min(numbers)}")
print(f"平均值: {calculate_average(numbers):.2f}")
print(f"偶数: {filter_even(numbers)}")
print(f"奇数: {filter_odd(numbers)}")
```

---

## 🎯 练习题

### 练习1：温度转换函数
```python
def celsius_to_fahrenheit(celsius):
    """摄氏度转华氏度"""
    return celsius * 9/5 + 32

def fahrenheit_to_celsius(fahrenheit):
    """华氏度转摄氏度"""
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    """摄氏度转开尔文"""
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    """开尔文转摄氏度"""
    return kelvin - 273.15

# 测试
print("=== 温度转换 ===")
c = 25
print(f"{c}°C = {celsius_to_fahrenheit(c):.1f}°F")
print(f"{c}°C = {celsius_to_kelvin(c):.1f}K")

f = 77
print(f"{f}°F = {fahrenheit_to_celsius(f):.1f}°C")

k = 298.15
print(f"{k}K = {kelvin_to_celsius(k):.1f}°C")
```

### 练习2：列表操作函数
```python
def remove_duplicates(lst):
    """移除列表中的重复元素"""
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

def merge_lists(list1, list2):
    """合并两个列表并移除重复元素"""
    merged = list1 + list2
    return remove_duplicates(merged)

def find_common_elements(list1, list2):
    """找出两个列表的共同元素"""
    common = []
    for item in list1:
        if item in list2 and item not in common:
            common.append(item)
    return common

# 测试
list_a = [1, 2, 3, 4, 5, 3, 2]
list_b = [3, 4, 5, 6, 7, 8]

print("=== 列表操作 ===")
print(f"列表A: {list_a}")
print(f"列表B: {list_b}")
print(f"A去重: {remove_duplicates(list_a)}")
print(f"合并去重: {merge_lists(list_a, list_b)}")
print(f"共同元素: {find_common_elements(list_a, list_b)}")
```

### 练习3：密码验证函数
```python
def check_password_length(password, min_length=8):
    """检查密码长度"""
    return len(password) >= min_length

def has_uppercase(password):
    """检查是否包含大写字母"""
    for char in password:
        if char.isupper():
            return True
    return False

def has_lowercase(password):
    """检查是否包含小写字母"""
    for char in password:
        if char.islower():
            return True
    return False

def has_digit(password):
    """检查是否包含数字"""
    for char in password:
        if char.isdigit():
            return True
    return False

def has_special_char(password):
    """检查是否包含特殊字符"""
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    for char in password:
        if char in special_chars:
            return True
    return False

def validate_password(password):
    """综合验证密码强度"""
    checks = {
        "长度足够": check_password_length(password),
        "包含大写字母": has_uppercase(password),
        "包含小写字母": has_lowercase(password),
        "包含数字": has_digit(password),
        "包含特殊字符": has_special_char(password)
    }
    
    passed = sum(checks.values())
    total = len(checks)
    
    print(f"密码: {password}")
    for check, result in checks.items():
        status = "✓" if result else "✗"
        print(f"  {status} {check}")
    
    if passed == total:
        return "强密码"
    elif passed >= 3:
        return "中等密码"
    else:
        return "弱密码"

# 测试
passwords = ["123", "password", "Password123", "MyP@ssw0rd!"]
print("=== 密码验证 ===")
for pwd in passwords:
    strength = validate_password(pwd)
    print(f"强度: {strength}\n")
```

---

## 🚀 今天的项目：多功能计算器

**项目描述：** 创建一个功能丰富的计算器程序

**功能要求：**
1. 基本数学运算（+、-、×、÷）
2. 高级运算（幂、开方、阶乘）
3. 三角函数（sin、cos、tan）
4. 单位转换（长度、重量、温度）
5. 历史记录功能
6. 用户友好的菜单界面

**项目文件：** `project_calculator.py`

---

## ✅ 今天的检查清单

完成以下任务，今天的学习就算完成了：

- [ ] 理解函数的概念和作用
- [ ] 学会定义和调用函数
- [ ] 掌握函数参数的使用
- [ ] 理解返回值的概念
- [ ] 掌握函数的作用域
- [ ] 完成3个练习题
- [ ] 完成多功能计算器项目

---

## 💡 重要概念

### 函数命名规范
- 使用小写字母和下划线
- 名称要有意义，说明函数的作用
- 动词开头：`calculate_area()`, `get_user_input()`

### DRY原则
**Don't Repeat Yourself** - 不要重复自己
- 如果发现相同的代码写了多次，考虑写成函数
- 一个函数只做一件事情

### 函数设计原则
1. **单一职责**：一个函数只做一件事
2. **参数合理**：参数不要太多（一般不超过5个）
3. **返回值明确**：返回值类型要一致
4. **无副作用**：尽量不修改全局变量

---

## 📚 扩展阅读

- [Python官方教程 - 函数](https://docs.python.org/zh-cn/3/tutorial/controlflow.html#defining-functions)
- [Python函数最佳实践](https://realpython.com/python-functions/)

---

## 🎓 明天学什么？

**第5天：面向对象编程**
- 学习类和对象的概念
- 理解属性和方法
- 学习继承和多态

---

**恭喜！你已经掌握了函数编程！** 🎉
