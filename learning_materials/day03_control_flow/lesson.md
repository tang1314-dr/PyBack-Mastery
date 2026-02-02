# 第3天：控制流（条件和循环）

## 🎯 今天的学习目标

学完今天的内容，你将能够：
- ✅ 使用if/else语句进行条件判断
- ✅ 使用for循环遍历数据
- ✅ 使用while循环重复执行代码
- ✅ 理解break和continue的用法
- ✅ 掌握循环的嵌套使用

**预计学习时间：** 2-3小时

---

## 📖 理论知识

### 1. 条件语句（if/else）

条件语句让程序能够根据不同情况执行不同的代码。

#### 基本if语句
```python
age = 18

if age >= 18:
    print("你已经成年了")
    print("可以投票了")

print("程序继续执行")
```

#### if-else语句
```python
score = 85

if score >= 60:
    print("考试通过")
else:
    print("考试不通过")
```

#### if-elif-else语句
```python
score = 85

if score >= 90:
    print("优秀")
elif score >= 80:
    print("良好")
elif score >= 70:
    print("中等")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```

#### 比较运算符
```python
# 数值比较
print(5 > 3)    # True
print(5 < 3)    # False
print(5 == 5)   # True
print(5 != 3)   # True
print(5 >= 5)   # True
print(5 <= 3)   # False

# 字符串比较
print("apple" == "apple")  # True
print("apple" < "banana")  # True (按字母顺序)
```

#### 逻辑运算符
```python
age = 25
has_license = True

# and：两个条件都为True
if age >= 18 and has_license:
    print("可以开车")

# or：至少一个条件为True
weather = "sunny"
if weather == "sunny" or weather == "cloudy":
    print("适合出门")

# not：取反
is_raining = False
if not is_raining:
    print("没有下雨")
```

### 2. for循环

for循环用于遍历序列（如列表、字符串、范围等）。

#### 遍历列表
```python
fruits = ["苹果", "香蕉", "橙子"]

for fruit in fruits:
    print(f"我喜欢{fruit}")
```

#### 遍历字符串
```python
word = "Python"

for letter in word:
    print(letter)
```

#### 使用range()
```python
# range(n)：从0到n-1
for i in range(5):
    print(i)  # 输出：0, 1, 2, 3, 4

# range(start, stop)：从start到stop-1
for i in range(2, 8):
    print(i)  # 输出：2, 3, 4, 5, 6, 7

# range(start, stop, step)：指定步长
for i in range(0, 10, 2):
    print(i)  # 输出：0, 2, 4, 6, 8
```

#### 遍历字典
```python
student = {"name": "小明", "age": 20, "grade": "大二"}

# 遍历键
for key in student:
    print(key)

# 遍历值
for value in student.values():
    print(value)

# 遍历键值对
for key, value in student.items():
    print(f"{key}: {value}")
```

#### enumerate()函数
```python
fruits = ["苹果", "香蕉", "橙子"]

for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
# 输出：
# 0: 苹果
# 1: 香蕉
# 2: 橙子
```

### 3. while循环

while循环在条件为True时重复执行代码。

#### 基本while循环
```python
count = 0

while count < 5:
    print(f"计数: {count}")
    count += 1  # 等同于 count = count + 1

print("循环结束")
```

#### 用户输入循环
```python
password = ""

while password != "123456":
    password = input("请输入密码: ")
    if password != "123456":
        print("密码错误，请重试")

print("密码正确！")
```

### 4. 循环控制

#### break：跳出循环
```python
for i in range(10):
    if i == 5:
        break  # 当i等于5时跳出循环
    print(i)
# 输出：0, 1, 2, 3, 4
```

#### continue：跳过本次循环
```python
for i in range(10):
    if i % 2 == 0:  # 如果是偶数
        continue    # 跳过本次循环
    print(i)
# 输出：1, 3, 5, 7, 9
```

### 5. 嵌套循环

循环内部可以包含另一个循环。

```python
# 打印乘法表
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print("---")
```

---

## 💻 代码示例

### 示例1：成绩等级判断
```python
def get_grade(score):
    """根据分数返回等级"""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

# 测试多个学生的成绩
students = [
    {"name": "张三", "score": 95},
    {"name": "李四", "score": 82},
    {"name": "王五", "score": 67},
    {"name": "赵六", "score": 45}
]

print("=== 成绩等级 ===")
for student in students:
    name = student["name"]
    score = student["score"]
    grade = get_grade(score)
    print(f"{name}: {score}分 -> {grade}等级")
```

### 示例2：数字猜测游戏
```python
import random

def guess_number_game():
    """数字猜测游戏"""
    # 生成1-100之间的随机数
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("=== 数字猜测游戏 ===")
    print("我想了一个1-100之间的数字，你能猜出来吗？")
    print(f"你有{max_attempts}次机会")
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"第{attempts + 1}次猜测，请输入数字: "))
            attempts += 1
            
            if guess == secret_number:
                print(f"🎉 恭喜你！猜对了！数字就是{secret_number}")
                print(f"你用了{attempts}次就猜对了！")
                break
            elif guess < secret_number:
                print("太小了！")
            else:
                print("太大了！")
                
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"还有{remaining}次机会")
        
        except ValueError:
            print("请输入有效的数字！")
            attempts -= 1  # 无效输入不计入次数
    
    else:
        print(f"😢 游戏结束！正确答案是{secret_number}")

# 运行游戏
guess_number_game()
```

### 示例3：购物车计算
```python
def calculate_shopping_cart():
    """购物车价格计算"""
    cart = [
        {"name": "苹果", "price": 5.5, "quantity": 3},
        {"name": "香蕉", "price": 3.2, "quantity": 5},
        {"name": "橙子", "price": 4.8, "quantity": 2},
        {"name": "牛奶", "price": 12.5, "quantity": 1}
    ]
    
    print("=== 购物车 ===")
    total = 0
    
    for item in cart:
        name = item["name"]
        price = item["price"]
        quantity = item["quantity"]
        subtotal = price * quantity
        total += subtotal
        
        print(f"{name}: ¥{price} x {quantity} = ¥{subtotal:.2f}")
    
    print(f"{'='*30}")
    print(f"总计: ¥{total:.2f}")
    
    # 计算折扣
    if total >= 100:
        discount = total * 0.1  # 9折
        final_price = total - discount
        print(f"满100减10%: -¥{discount:.2f}")
        print(f"实付: ¥{final_price:.2f}")
    elif total >= 50:
        discount = 5  # 减5元
        final_price = total - discount
        print(f"满50减5: -¥{discount:.2f}")
        print(f"实付: ¥{final_price:.2f}")

calculate_shopping_cart()
```

---

## 🎯 练习题

### 练习1：判断奇偶数
```python
def check_odd_even():
    """判断1-20中的奇偶数"""
    print("=== 奇偶数判断 ===")
    
    for num in range(1, 21):
        if num % 2 == 0:
            print(f"{num} 是偶数")
        else:
            print(f"{num} 是奇数")

check_odd_even()
```

### 练习2：计算阶乘
```python
def calculate_factorial(n):
    """计算n的阶乘"""
    if n < 0:
        return "负数没有阶乘"
    
    factorial = 1
    for i in range(1, n + 1):
        factorial *= i
    
    return factorial

# 测试
for i in range(6):
    result = calculate_factorial(i)
    print(f"{i}! = {result}")
```

### 练习3：找出质数
```python
def is_prime(num):
    """判断是否为质数"""
    if num < 2:
        return False
    
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    
    return True

def find_primes(limit):
    """找出小于limit的所有质数"""
    primes = []
    
    for num in range(2, limit):
        if is_prime(num):
            primes.append(num)
    
    return primes

# 找出小于50的质数
primes = find_primes(50)
print(f"小于50的质数: {primes}")
print(f"共有{len(primes)}个质数")
```

---

## 🚀 今天的项目：猜数字游戏（完整版）

**项目描述：** 创建一个功能完整的猜数字游戏

**功能要求：**
1. 随机生成1-100之间的数字
2. 用户有7次猜测机会
3. 每次猜测后给出提示（太大/太小）
4. 猜对后显示用时和次数
5. 支持重新开始游戏
6. 记录最佳成绩

```python
import random
import time

class GuessNumberGame:
    def __init__(self):
        self.best_score = None
        self.games_played = 0
    
    def play_game(self):
        """开始一局游戏"""
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 7
        start_time = time.time()
        
        print("\n" + "="*40)
        print("🎮 数字猜测游戏")
        print("="*40)
        print("我想了一个1-100之间的数字")
        print(f"你有{max_attempts}次机会猜出来！")
        print("输入'quit'可以退出游戏")
        
        while attempts < max_attempts:
            try:
                user_input = input(f"\n第{attempts + 1}次猜测: ")
                
                if user_input.lower() == 'quit':
                    print("游戏退出")
                    return False
                
                guess = int(user_input)
                attempts += 1
                
                if guess == secret_number:
                    end_time = time.time()
                    game_time = end_time - start_time
                    
                    print(f"\n🎉 恭喜你！猜对了！")
                    print(f"正确答案: {secret_number}")
                    print(f"用时: {game_time:.1f}秒")
                    print(f"尝试次数: {attempts}")
                    
                    # 更新最佳成绩
                    if self.best_score is None or attempts < self.best_score:
                        self.best_score = attempts
                        print("🏆 新纪录！")
                    
                    self.games_played += 1
                    return True
                
                elif guess < secret_number:
                    remaining = max_attempts - attempts
                    if remaining > 0:
                        print(f"太小了！还有{remaining}次机会")
                    
                elif guess > secret_number:
                    remaining = max_attempts - attempts
                    if remaining > 0:
                        print(f"太大了！还有{remaining}次机会")
                
                # 给出范围提示
                if attempts == 3:
                    if secret_number <= 50:
                        print("💡 提示：答案在1-50之间")
                    else:
                        print("💡 提示：答案在51-100之间")
            
            except ValueError:
                print("❌ 请输入有效的数字！")
                attempts -= 1  # 无效输入不计入次数
        
        # 游戏失败
        print(f"\n😢 游戏结束！正确答案是{secret_number}")
        self.games_played += 1
        return False
    
    def show_stats(self):
        """显示游戏统计"""
        print("\n" + "="*30)
        print("📊 游戏统计")
        print("="*30)
        print(f"游戏次数: {self.games_played}")
        if self.best_score:
            print(f"最佳成绩: {self.best_score}次")
        else:
            print("最佳成绩: 暂无")
    
    def main_menu(self):
        """主菜单"""
        print("🎮 欢迎来到数字猜测游戏！")
        
        while True:
            print("\n" + "="*30)
            print("请选择:")
            print("1. 开始游戏")
            print("2. 查看统计")
            print("3. 退出")
            
            choice = input("请输入选择 (1-3): ")
            
            if choice == '1':
                self.play_game()
                
                # 询问是否继续
                while True:
                    continue_game = input("\n是否继续游戏？(y/n): ").lower()
                    if continue_game in ['y', 'yes', '是']:
                        self.play_game()
                    elif continue_game in ['n', 'no', '否']:
                        break
                    else:
                        print("请输入 y 或 n")
            
            elif choice == '2':
                self.show_stats()
            
            elif choice == '3':
                print("谢谢游戏！再见！👋")
                break
            
            else:
                print("❌ 无效选择，请重试")

# 运行游戏
if __name__ == "__main__":
    game = GuessNumberGame()
    game.main_menu()
```

---

## ✅ 今天的检查清单

完成以下任务，今天的学习就算完成了：

- [ ] 理解if/else条件语句
- [ ] 掌握for循环的使用
- [ ] 掌握while循环的使用
- [ ] 理解break和continue
- [ ] 完成3个练习题
- [ ] 完成猜数字游戏项目

---

## 💡 重要概念

### 缩进很重要！
Python使用缩进来表示代码块，通常使用4个空格：
```python
if True:
    print("这行有缩进")
    print("这行也有缩进")
print("这行没有缩进")
```

### 循环的选择
- **for循环**：知道循环次数或需要遍历序列时使用
- **while循环**：不知道具体循环次数，只知道循环条件时使用

### 避免无限循环
```python
# 危险！无限循环
# while True:
#     print("这会一直执行")

# 正确的做法
count = 0
while count < 10:
    print(count)
    count += 1  # 别忘了更新条件变量！
```

---

## 📚 扩展阅读

- [Python官方教程 - 控制流](https://docs.python.org/zh-cn/3/tutorial/controlflow.html)
- [Python官方教程 - 循环](https://docs.python.org/zh-cn/3/tutorial/controlflow.html#for-statements)

---

## 🎓 明天学什么？

**第4天：函数**
- 学习如何定义和调用函数
- 理解参数和返回值
- 学习函数的作用域

---

**恭喜！你已经掌握了程序的控制流程！** 🎉