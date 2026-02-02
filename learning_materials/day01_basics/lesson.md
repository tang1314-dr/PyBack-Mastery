# 第1天：Python基础 - 变量和数据类型

## 🎯 今天的学习目标

学完今天的内容，你将能够：
- ✅ 理解什么是变量
- ✅ 使用Python的基本数据类型
- ✅ 进行简单的数据操作
- ✅ 编写你的第一个Python程序

**预计学习时间：** 2-3小时

---

## 📖 理论知识

### 1. 什么是变量？

变量就像一个盒子，用来存储数据。

```python
# 创建一个变量
name = "小明"
age = 25

# 使用变量
print(name)  # 输出：小明
print(age)   # 输出：25
```

**变量命名规则：**
- 只能包含字母、数字和下划线
- 不能以数字开头
- 区分大小写（`name` 和 `Name` 是不同的变量）
- 使用有意义的名字（`age` 比 `a` 好）

### 2. 基本数据类型

#### 整数（int）
```python
age = 25
year = 2024
temperature = -5
```

#### 浮点数（float）
```python
height = 1.75
price = 99.99
pi = 3.14159
```

#### 字符串（str）
```python
name = "小明"
city = '北京'
message = """这是一个
多行字符串"""
```

#### 布尔值（bool）
```python
is_student = True
is_working = False
```

### 3. 基本操作

#### 数字运算
```python
# 加减乘除
result = 10 + 5   # 15
result = 10 - 5   # 5
result = 10 * 5   # 50
result = 10 / 5   # 2.0

# 幂运算和取余
result = 2 ** 3   # 8 (2的3次方)
result = 10 % 3   # 1 (10除以3的余数)
```

#### 字符串操作
```python
# 字符串拼接
first_name = "张"
last_name = "三"
full_name = first_name + last_name  # "张三"

# 字符串重复
laugh = "哈" * 3  # "哈哈哈"

# 字符串格式化
name = "小明"
age = 25
message = f"我叫{name}，今年{age}岁"
print(message)  # 我叫小明，今年25岁
```

---

## 💻 代码示例

### 示例1：个人信息
```python
# 定义变量
name = "小明"
age = 25
height = 1.75
is_student = True

# 打印信息
print("=== 个人信息 ===")
print(f"姓名: {name}")
print(f"年龄: {age}岁")
print(f"身高: {height}米")
print(f"是否学生: {is_student}")
```

**运行这个代码：**
1. 创建文件 `example1.py`
2. 复制上面的代码
3. 运行：`python example1.py`

### 示例2：简单计算器
```python
# 输入两个数字
num1 = 10
num2 = 5

# 进行各种运算
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
```

### 示例3：用户输入
```python
# 获取用户输入
name = input("请输入你的名字: ")
age = input("请输入你的年龄: ")

# 显示欢迎信息
print(f"\n你好，{name}！")
print(f"你今年{age}岁了。")
```

---

## 🎯 练习题

### 练习1：温度转换
编写程序，将摄氏度转换为华氏度。
公式：华氏度 = 摄氏度 × 9/5 + 32

```python
# 你的代码
celsius = 25
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit}°F")
```

### 练习2：计算圆的面积
给定半径，计算圆的面积。
公式：面积 = π × 半径²

```python
# 你的代码
pi = 3.14159
radius = 5
area = pi * radius ** 2
print(f"半径为{radius}的圆，面积是{area}")
```

### 练习3：个人简介生成器
创建一个程序，输入姓名、年龄、城市，生成个人简介。

```python
# 你的代码
name = input("姓名: ")
age = input("年龄: ")
city = input("城市: ")

intro = f"大家好，我叫{name}，今年{age}岁，来自{city}。"
print(intro)
```

---

## 🚀 今天的项目：BMI计算器

**项目描述：** 创建一个BMI（身体质量指数）计算器

**功能要求：**
1. 输入身高（米）和体重（公斤）
2. 计算BMI = 体重 / (身高²)
3. 显示BMI值和健康状态

**BMI标准：**
- < 18.5: 偏瘦
- 18.5-24.9: 正常
- 25-29.9: 偏胖
- >= 30: 肥胖

**代码框架：**
```python
# BMI计算器

# 1. 获取用户输入
height = float(input("请输入身高（米）: "))
weight = float(input("请输入体重（公斤）: "))

# 2. 计算BMI
bmi = weight / (height ** 2)

# 3. 显示结果
print(f"\n你的BMI是: {bmi:.2f}")

# 4. 判断健康状态（明天学习if语句后可以完善）
print("BMI标准：")
print("< 18.5: 偏瘦")
print("18.5-24.9: 正常")
print("25-29.9: 偏胖")
print(">= 30: 肥胖")
```

**保存为 `bmi_calculator.py` 并运行！**

---

## ✅ 今天的检查清单

完成以下任务，今天的学习就算完成了：

- [ ] 理解什么是变量
- [ ] 知道4种基本数据类型
- [ ] 能够进行数字运算
- [ ] 能够操作字符串
- [ ] 完成3个练习题
- [ ] 完成BMI计算器项目

---

## 📚 扩展阅读

- [Python官方教程 - 变量](https://docs.python.org/zh-cn/3/tutorial/introduction.html)
- [廖雪峰Python教程 - 数据类型](https://www.liaoxuefeng.com/wiki/1016959663602400/1017063826246112)

---

## 🎓 明天学什么？

**第2天：列表和字典**
- 学习如何存储多个数据
- 学习列表的操作
- 学习字典的使用

---

**加油！你已经迈出了学习Python的第一步！** 🎉
