# 第2天：列表和字典

## 🎯 今天的学习目标

学完今天的内容，你将能够：
- ✅ 使用列表存储多个数据
- ✅ 掌握列表的常用操作
- ✅ 使用字典存储键值对数据
- ✅ 掌握字典的常用操作
- ✅ 理解何时使用列表，何时使用字典

**预计学习时间：** 2-3小时

---

## 📖 理论知识

### 1. 列表（List）

列表是用来存储多个数据的容器，可以存储任何类型的数据。

#### 创建列表
```python
# 空列表
empty_list = []

# 数字列表
numbers = [1, 2, 3, 4, 5]

# 字符串列表
fruits = ["苹果", "香蕉", "橙子"]

# 混合类型列表
mixed = [1, "hello", 3.14, True]
```

#### 访问列表元素
```python
fruits = ["苹果", "香蕉", "橙子", "葡萄"]

# 通过索引访问（从0开始）
print(fruits[0])   # 苹果（第一个）
print(fruits[1])   # 香蕉（第二个）
print(fruits[-1])  # 葡萄（最后一个）
print(fruits[-2])  # 橙子（倒数第二个）
```

#### 列表切片
```python
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(numbers[2:5])    # [2, 3, 4] (从索引2到5，不包括5)
print(numbers[:3])     # [0, 1, 2] (从开始到索引3)
print(numbers[5:])     # [5, 6, 7, 8, 9] (从索引5到结束)
print(numbers[::2])    # [0, 2, 4, 6, 8] (每隔一个取一个)
```

#### 修改列表
```python
fruits = ["苹果", "香蕉", "橙子"]

# 修改元素
fruits[1] = "草莓"
print(fruits)  # ["苹果", "草莓", "橙子"]

# 添加元素
fruits.append("葡萄")        # 在末尾添加
fruits.insert(1, "西瓜")     # 在指定位置插入

# 删除元素
fruits.remove("苹果")        # 删除指定元素
last = fruits.pop()          # 删除并返回最后一个元素
del fruits[0]                # 删除指定索引的元素
```

#### 列表常用方法
```python
numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# 长度
print(len(numbers))          # 8

# 排序
numbers.sort()               # 原地排序
sorted_nums = sorted(numbers)  # 返回新列表

# 反转
numbers.reverse()

# 查找
print(numbers.index(5))      # 返回5的索引
print(numbers.count(1))      # 统计1出现的次数

# 判断
print(5 in numbers)          # True
print(10 in numbers)         # False
```

### 2. 字典（Dictionary）

字典是用来存储键值对的容器，通过键来访问值。

#### 创建字典
```python
# 空字典
empty_dict = {}

# 创建字典
person = {
    "name": "小明",
    "age": 25,
    "city": "北京"
}

# 使用dict()函数
person2 = dict(name="小红", age=23, city="上海")
```

#### 访问字典
```python
person = {
    "name": "小明",
    "age": 25,
    "city": "北京"
}

# 通过键访问值
print(person["name"])        # 小明
print(person.get("age"))     # 25
print(person.get("job", "未知"))  # 未知（键不存在时返回默认值）
```

#### 修改字典
```python
person = {
    "name": "小明",
    "age": 25
}

# 修改值
person["age"] = 26

# 添加新键值对
person["city"] = "北京"
person["job"] = "程序员"

# 删除键值对
del person["age"]
removed_value = person.pop("city")  # 删除并返回值
```

#### 字典常用方法
```python
person = {
    "name": "小明",
    "age": 25,
    "city": "北京"
}

# 获取所有键
print(person.keys())         # dict_keys(['name', 'age', 'city'])

# 获取所有值
print(person.values())       # dict_values(['小明', 25, '北京'])

# 获取所有键值对
print(person.items())        # dict_items([('name', '小明'), ...])

# 判断键是否存在
print("name" in person)      # True
print("job" in person)       # False

# 获取字典长度
print(len(person))           # 3
```

### 3. 列表 vs 字典

**使用列表的场景：**
- 存储有序的数据
- 需要通过位置访问数据
- 数据类型相同或相似
- 例如：成绩列表、购物清单

**使用字典的场景：**
- 存储键值对数据
- 需要通过名称访问数据
- 数据有明确的标识
- 例如：个人信息、配置项

---

## 💻 代码示例

### 示例1：购物清单管理
```python
# 创建购物清单
shopping_list = ["苹果", "牛奶", "面包"]

print("=== 购物清单 ===")
print(f"共有 {len(shopping_list)} 项")
for i, item in enumerate(shopping_list, 1):
    print(f"{i}. {item}")

# 添加商品
shopping_list.append("鸡蛋")
shopping_list.append("香蕉")

print("\n添加商品后:")
for i, item in enumerate(shopping_list, 1):
    print(f"{i}. {item}")

# 删除商品
shopping_list.remove("面包")

print("\n删除面包后:")
for i, item in enumerate(shopping_list, 1):
    print(f"{i}. {item}")
```

### 示例2：学生信息管理
```python
# 创建学生信息
student = {
    "name": "张三",
    "age": 20,
    "grade": "大二",
    "major": "计算机科学",
    "scores": {
        "数学": 95,
        "英语": 88,
        "编程": 92
    }
}

print("=== 学生信息 ===")
print(f"姓名: {student['name']}")
print(f"年龄: {student['age']}")
print(f"年级: {student['grade']}")
print(f"专业: {student['major']}")

print("\n成绩:")
for subject, score in student['scores'].items():
    print(f"  {subject}: {score}分")

# 计算平均分
scores = student['scores'].values()
average = sum(scores) / len(scores)
print(f"\n平均分: {average:.2f}")
```

### 示例3：班级成绩统计
```python
# 多个学生的成绩
students = [
    {"name": "张三", "score": 95},
    {"name": "李四", "score": 88},
    {"name": "王五", "score": 92},
    {"name": "赵六", "score": 85}
]

print("=== 班级成绩 ===")
for student in students:
    print(f"{student['name']}: {student['score']}分")

# 统计
scores = [s['score'] for s in students]
print(f"\n最高分: {max(scores)}")
print(f"最低分: {min(scores)}")
print(f"平均分: {sum(scores) / len(scores):.2f}")

# 找出最高分的学生
top_student = max(students, key=lambda s: s['score'])
print(f"最高分学生: {top_student['name']} ({top_student['score']}分)")
```

---

## 🎯 练习题

### 练习1：列表操作
创建一个数字列表，完成以下操作：
```python
numbers = [5, 2, 8, 1, 9, 3, 7]

# 1. 打印列表长度
print(f"列表长度: {len(numbers)}")

# 2. 打印最大值和最小值
print(f"最大值: {max(numbers)}")
print(f"最小值: {min(numbers)}")

# 3. 对列表排序并打印
numbers.sort()
print(f"排序后: {numbers}")

# 4. 计算所有数字的和
total = sum(numbers)
print(f"总和: {total}")

# 5. 计算平均值
average = total / len(numbers)
print(f"平均值: {average:.2f}")
```

### 练习2：字典操作
创建一个图书信息字典：
```python
book = {
    "title": "Python编程",
    "author": "张三",
    "year": 2023,
    "price": 89.00
}

# 1. 打印所有信息
print("=== 图书信息 ===")
for key, value in book.items():
    print(f"{key}: {value}")

# 2. 添加出版社信息
book["publisher"] = "人民邮电出版社"

# 3. 修改价格（打8折）
book["price"] = book["price"] * 0.8

# 4. 打印更新后的信息
print("\n=== 更新后 ===")
for key, value in book.items():
    print(f"{key}: {value}")
```

### 练习3：综合应用
创建一个通讯录：
```python
contacts = [
    {"name": "张三", "phone": "13800138000", "email": "zhangsan@example.com"},
    {"name": "李四", "phone": "13900139000", "email": "lisi@example.com"},
    {"name": "王五", "phone": "13700137000", "email": "wangwu@example.com"}
]

# 1. 打印所有联系人
print("=== 通讯录 ===")
for contact in contacts:
    print(f"{contact['name']}: {contact['phone']}")

# 2. 添加新联系人
new_contact = {
    "name": "赵六",
    "phone": "13600136000",
    "email": "zhaoliu@example.com"
}
contacts.append(new_contact)

# 3. 查找联系人（按名字）
name_to_find = "李四"
for contact in contacts:
    if contact['name'] == name_to_find:
        print(f"\n找到联系人: {contact['name']}")
        print(f"电话: {contact['phone']}")
        print(f"邮箱: {contact['email']}")
        break
```

---

## 🚀 今天的项目：待办事项管理器

**项目描述：** 创建一个简单的待办事项管理器

**功能要求：**
1. 添加待办事项
2. 查看所有待办事项
3. 标记事项为完成
4. 删除事项
5. 统计完成情况

**代码框架：**
```python
# 待办事项管理器

# 存储待办事项的列表
todos = []

def add_todo(task):
    """添加待办事项"""
    todo = {
        "task": task,
        "completed": False
    }
    todos.append(todo)
    print(f"✅ 已添加: {task}")

def show_todos():
    """显示所有待办事项"""
    if not todos:
        print("📝 暂无待办事项")
        return
    
    print("\n=== 待办事项列表 ===")
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo["completed"] else " "
        print(f"{i}. [{status}] {todo['task']}")

def complete_todo(index):
    """标记事项为完成"""
    if 0 <= index < len(todos):
        todos[index]["completed"] = True
        print(f"✅ 已完成: {todos[index]['task']}")
    else:
        print("❌ 无效的编号")

def delete_todo(index):
    """删除事项"""
    if 0 <= index < len(todos):
        task = todos[index]["task"]
        todos.pop(index)
        print(f"🗑️  已删除: {task}")
    else:
        print("❌ 无效的编号")

def show_stats():
    """显示统计信息"""
    total = len(todos)
    completed = sum(1 for todo in todos if todo["completed"])
    pending = total - completed
    
    print("\n=== 统计信息 ===")
    print(f"总计: {total}")
    print(f"已完成: {completed}")
    print(f"待完成: {pending}")
    if total > 0:
        percentage = (completed / total) * 100
        print(f"完成率: {percentage:.1f}%")

# 测试代码
add_todo("学习Python列表")
add_todo("学习Python字典")
add_todo("完成练习题")
show_todos()

complete_todo(0)  # 完成第一项
show_todos()

show_stats()
```

---

## ✅ 今天的检查清单

完成以下任务，今天的学习就算完成了：

- [ ] 理解列表的概念和用法
- [ ] 掌握列表的常用操作
- [ ] 理解字典的概念和用法
- [ ] 掌握字典的常用操作
- [ ] 完成3个练习题
- [ ] 完成待办事项管理器项目

---

## 💡 重要概念

### 列表索引
- 正向索引从0开始：0, 1, 2, 3...
- 反向索引从-1开始：-1（最后一个）, -2, -3...

### 可变 vs 不可变
- 列表是可变的：可以修改、添加、删除元素
- 字符串是不可变的：不能修改单个字符

### 列表推导式（高级）
```python
# 创建1-10的平方列表
squares = [x**2 for x in range(1, 11)]
print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 筛选偶数
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
print(evens)  # [2, 4, 6, 8, 10]
```

---

## 📚 扩展阅读

- [Python官方教程 - 列表](https://docs.python.org/zh-cn/3/tutorial/datastructures.html#more-on-lists)
- [Python官方教程 - 字典](https://docs.python.org/zh-cn/3/tutorial/datastructures.html#dictionaries)

---

## 🎓 明天学什么？

**第3天：控制流（if/else和循环）**
- 学习条件判断
- 学习for循环和while循环
- 学习如何控制程序流程

---

**继续加油！你已经掌握了Python的重要数据结构！** 🎉
