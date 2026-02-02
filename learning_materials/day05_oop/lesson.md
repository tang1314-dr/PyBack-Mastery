# 第5天：面向对象编程 (OOP)

## 🎯 学习目标

今天我们将学习Python中的面向对象编程，这是编程中的一个重要概念，能帮助我们更好地组织和管理代码。

- 理解类和对象的概念
- 学会定义类和创建对象
- 掌握属性和方法的使用
- 理解继承的概念
- 学会使用特殊方法（魔法方法）

## 📚 理论知识

### 什么是面向对象编程？

面向对象编程（OOP）是一种编程范式，它将数据和操作数据的方法组织在一起，形成"对象"。

**核心概念：**
- **类（Class）**：对象的模板或蓝图
- **对象（Object）**：类的实例
- **属性（Attribute）**：对象的数据
- **方法（Method）**：对象的行为

### 1. 类和对象

```python
# 定义一个类
class Person:
    def __init__(self, name, age):
        self.name = name  # 属性
        self.age = age    # 属性
    
    def introduce(self):  # 方法
        return f"我叫{self.name}，今年{self.age}岁"

# 创建对象（实例化）
person1 = Person("小明", 25)
person2 = Person("小红", 23)

print(person1.introduce())  # 我叫小明，今年25岁
print(person2.introduce())  # 我叫小红，今年23岁
```

### 2. 构造方法 `__init__`

`__init__` 是一个特殊方法，在创建对象时自动调用，用于初始化对象的属性。

```python
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_running = False  # 默认值
    
    def start(self):
        self.is_running = True
        print(f"{self.brand} {self.model} 启动了！")
    
    def stop(self):
        self.is_running = False
        print(f"{self.brand} {self.model} 停止了！")
```

### 3. 类属性 vs 实例属性

```python
class Student:
    school = "北京大学"  # 类属性，所有实例共享
    
    def __init__(self, name, grade):
        self.name = name      # 实例属性，每个实例独有
        self.grade = grade    # 实例属性

# 访问类属性
print(Student.school)  # 北京大学

# 创建实例
student1 = Student("张三", 90)
student2 = Student("李四", 85)

print(student1.school)  # 北京大学
print(student2.school)  # 北京大学
print(student1.name)    # 张三
print(student2.name)    # 李四
```

### 4. 继承

继承允许我们创建一个新类，继承另一个类的属性和方法。

```python
# 父类（基类）
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        pass  # 抽象方法，子类需要实现

# 子类（派生类）
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # 调用父类的构造方法
        self.breed = breed
    
    def speak(self):
        return f"{self.name} 汪汪叫"

class Cat(Animal):
    def __init__(self, name, color):
        super().__init__(name)
        self.color = color
    
    def speak(self):
        return f"{self.name} 喵喵叫"

# 使用继承
dog = Dog("旺财", "金毛")
cat = Cat("咪咪", "白色")

print(dog.speak())  # 旺财 汪汪叫
print(cat.speak())  # 咪咪 喵喵叫
```

### 5. 特殊方法（魔法方法）

Python中有很多特殊方法，以双下划线开头和结尾：

```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def __str__(self):
        # 定义对象的字符串表示
        return f"《{self.title}》 - {self.author}"
    
    def __len__(self):
        # 定义len()函数的行为
        return self.pages
    
    def __eq__(self, other):
        # 定义相等比较的行为
        return self.title == other.title and self.author == other.author

# 使用特殊方法
book1 = Book("Python编程", "张三", 300)
book2 = Book("Python编程", "张三", 300)

print(book1)        # 《Python编程》 - 张三
print(len(book1))   # 300
print(book1 == book2)  # True
```

### 6. 封装和私有属性

使用下划线来表示私有属性和方法：

```python
class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number
        self.__balance = initial_balance  # 私有属性
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False
    
    def get_balance(self):
        return self.__balance
    
    def __validate_transaction(self, amount):  # 私有方法
        return amount > 0

# 使用封装
account = BankAccount("123456", 1000)
account.deposit(500)
print(account.get_balance())  # 1500

# 无法直接访问私有属性
# print(account.__balance)  # 会报错
```

## 💡 实践练习

### 练习1：创建一个学生类

```python
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
            return True
        return False
    
    def get_average(self):
        if self.grades:
            return sum(self.grades) / len(self.grades)
        return 0
    
    def __str__(self):
        return f"学生：{self.name}（学号：{self.student_id}）"

# 测试
student = Student("张三", "2023001")
student.add_grade(85)
student.add_grade(92)
student.add_grade(78)
print(student)
print(f"平均分：{student.get_average():.1f}")
```

### 练习2：创建一个图形类层次

```python
import math

class Shape:
    def __init__(self, color):
        self.color = color
    
    def area(self):
        raise NotImplementedError("子类必须实现area方法")
    
    def perimeter(self):
        raise NotImplementedError("子类必须实现perimeter方法")

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2
    
    def perimeter(self):
        return 2 * math.pi * self.radius

# 测试
rectangle = Rectangle("红色", 5, 3)
circle = Circle("蓝色", 4)

print(f"矩形面积：{rectangle.area()}")
print(f"圆形面积：{circle.area():.2f}")
```

## 🔍 常见错误和注意事项

### 1. 忘记使用self

```python
# 错误示例
class Person:
    def __init__(self, name):
        name = name  # 错误：应该是 self.name = name
    
    def get_name(self):
        return name  # 错误：应该是 return self.name

# 正确示例
class Person:
    def __init__(self, name):
        self.name = name  # 正确
    
    def get_name(self):
        return self.name  # 正确
```

### 2. 继承时忘记调用父类构造方法

```python
# 错误示例
class Student(Person):
    def __init__(self, name, grade):
        self.grade = grade  # 错误：没有初始化父类

# 正确示例
class Student(Person):
    def __init__(self, name, grade):
        super().__init__(name)  # 正确：调用父类构造方法
        self.grade = grade
```

### 3. 类属性和实例属性混淆

```python
class Counter:
    count = 0  # 类属性
    
    def __init__(self):
        Counter.count += 1  # 正确：修改类属性
        self.instance_id = Counter.count  # 实例属性

# 创建实例
c1 = Counter()
c2 = Counter()
print(Counter.count)  # 2
print(c1.instance_id)  # 1
print(c2.instance_id)  # 2
```

## 🎯 今天的任务

1. **运行所有示例代码**：理解每个概念的实际应用
2. **完成练习题**：巩固类和对象的基本概念
3. **阅读完整教程**：深入理解面向对象编程
4. **完成今天的项目**：银行账户管理系统

## 📝 小结

今天我们学习了：

- **类和对象**：如何定义类和创建对象
- **属性和方法**：对象的数据和行为
- **继承**：代码复用和扩展
- **特殊方法**：自定义对象行为
- **封装**：数据保护和访问控制

面向对象编程是一个强大的编程范式，它能帮助我们：
- 更好地组织代码
- 提高代码的可重用性
- 使代码更容易维护和扩展

明天我们将开始综合项目，运用前面学到的所有知识！

## 🚀 下一步

完成今天的学习后：
1. 确保理解类和对象的基本概念
2. 练习定义自己的类
3. 尝试使用继承创建类层次
4. 准备开始综合项目开发

继续加油！你已经掌握了Python的核心概念！ 💪