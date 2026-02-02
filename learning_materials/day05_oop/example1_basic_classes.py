#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第5天示例1：基础类定义和使用

这个示例演示了：
1. 如何定义一个简单的类
2. 如何创建对象（实例化）
3. 如何使用属性和方法
4. 构造方法__init__的使用
"""

print("=== 第5天示例1：基础类定义和使用 ===\n")

# 1. 定义一个简单的Person类
class Person:
    """人员类 - 演示基本的类定义"""
    
    def __init__(self, name, age, city):
        """构造方法 - 初始化对象属性"""
        self.name = name
        self.age = age
        self.city = city
        print(f"创建了一个新的Person对象：{name}")
    
    def introduce(self):
        """自我介绍方法"""
        return f"大家好，我叫{self.name}，今年{self.age}岁，来自{self.city}"
    
    def have_birthday(self):
        """过生日 - 年龄增加1"""
        self.age += 1
        print(f"{self.name}过生日了！现在{self.age}岁了 🎂")
    
    def move_to(self, new_city):
        """搬家到新城市"""
        old_city = self.city
        self.city = new_city
        print(f"{self.name}从{old_city}搬到了{new_city}")

print("1. 创建Person对象：")
# 创建Person对象
person1 = Person("小明", 25, "北京")
person2 = Person("小红", 23, "上海")
person3 = Person("小刚", 27, "广州")

print("\n2. 调用对象方法：")
# 调用方法
print(person1.introduce())
print(person2.introduce())
print(person3.introduce())

print("\n3. 修改对象状态：")
# 修改对象状态
person1.have_birthday()
person2.move_to("深圳")

print("\n4. 再次查看对象状态：")
print(person1.introduce())
print(person2.introduce())

print("\n" + "="*50)

# 2. 定义一个Car类 - 演示更复杂的类
class Car:
    """汽车类 - 演示属性和方法的使用"""
    
    def __init__(self, brand, model, year, color="白色"):
        """初始化汽车对象"""
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0
        self.is_running = False
        self.fuel = 100  # 油量百分比
        
        print(f"制造了一辆{year}年的{color}{brand} {model}")
    
    def start_engine(self):
        """启动引擎"""
        if not self.is_running:
            self.is_running = True
            print(f"{self.brand} {self.model} 引擎启动！🚗")
        else:
            print(f"{self.brand} {self.model} 引擎已经在运行中")
    
    def stop_engine(self):
        """停止引擎"""
        if self.is_running:
            self.is_running = False
            self.speed = 0
            print(f"{self.brand} {self.model} 引擎停止")
        else:
            print(f"{self.brand} {self.model} 引擎已经停止")
    
    def accelerate(self, speed_increase):
        """加速"""
        if not self.is_running:
            print("请先启动引擎！")
            return
        
        if self.fuel <= 0:
            print("没油了！请加油 ⛽")
            return
        
        self.speed += speed_increase
        self.fuel -= speed_increase * 0.1  # 消耗燃油
        
        if self.speed > 120:
            self.speed = 120
            print("已达到最高限速120km/h")
        
        print(f"加速到 {self.speed}km/h，剩余油量：{self.fuel:.1f}%")
    
    def brake(self, speed_decrease):
        """刹车"""
        if not self.is_running:
            print("车辆未启动")
            return
        
        self.speed -= speed_decrease
        if self.speed < 0:
            self.speed = 0
        
        print(f"减速到 {self.speed}km/h")
    
    def refuel(self):
        """加油"""
        self.fuel = 100
        print(f"{self.brand} {self.model} 加满油了！⛽")
    
    def get_status(self):
        """获取车辆状态"""
        status = "运行中" if self.is_running else "停止"
        return f"""
{self.brand} {self.model} 状态报告：
- 颜色：{self.color}
- 年份：{self.year}
- 引擎：{status}
- 速度：{self.speed}km/h
- 油量：{self.fuel:.1f}%
"""

print("\n5. Car类演示：")
# 创建汽车对象
car1 = Car("丰田", "卡罗拉", 2023, "红色")
car2 = Car("本田", "雅阁", 2022)  # 使用默认颜色

print("\n6. 汽车操作演示：")
# 操作汽车
car1.start_engine()
car1.accelerate(30)
car1.accelerate(40)
car1.accelerate(60)  # 超过限速
car1.brake(20)

print(car1.get_status())

print("\n7. 油量测试：")
# 测试油量耗尽
for i in range(10):
    car1.accelerate(20)

car1.refuel()
car1.accelerate(30)

print("\n" + "="*50)

# 3. 定义一个BankAccount类 - 演示数据封装
class BankAccount:
    """银行账户类 - 演示封装和数据保护"""
    
    def __init__(self, account_holder, initial_balance=0):
        """初始化银行账户"""
        self.account_holder = account_holder
        self.__balance = initial_balance  # 私有属性
        self.__transaction_history = []   # 私有属性
        
        self.__add_transaction("开户", initial_balance)
        print(f"为 {account_holder} 开设账户，初始余额：¥{initial_balance}")
    
    def deposit(self, amount):
        """存款"""
        if amount <= 0:
            print("存款金额必须大于0")
            return False
        
        self.__balance += amount
        self.__add_transaction("存款", amount)
        print(f"存款 ¥{amount}，当前余额：¥{self.__balance}")
        return True
    
    def withdraw(self, amount):
        """取款"""
        if amount <= 0:
            print("取款金额必须大于0")
            return False
        
        if amount > self.__balance:
            print(f"余额不足！当前余额：¥{self.__balance}")
            return False
        
        self.__balance -= amount
        self.__add_transaction("取款", -amount)
        print(f"取款 ¥{amount}，当前余额：¥{self.__balance}")
        return True
    
    def get_balance(self):
        """查询余额"""
        return self.__balance
    
    def get_transaction_history(self):
        """获取交易历史"""
        return self.__transaction_history.copy()  # 返回副本，保护原数据
    
    def __add_transaction(self, transaction_type, amount):
        """私有方法：添加交易记录"""
        from datetime import datetime
        transaction = {
            'type': transaction_type,
            'amount': amount,
            'balance': self.__balance,
            'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.__transaction_history.append(transaction)
    
    def print_statement(self):
        """打印账户对账单"""
        print(f"\n=== {self.account_holder} 的账户对账单 ===")
        print(f"当前余额：¥{self.__balance}")
        print("\n交易历史：")
        for transaction in self.__transaction_history:
            print(f"{transaction['time']} | {transaction['type']} | "
                  f"¥{transaction['amount']} | 余额：¥{transaction['balance']}")

print("\n8. BankAccount类演示：")
# 创建银行账户
account1 = BankAccount("张三", 1000)
account2 = BankAccount("李四", 500)

print("\n9. 银行操作演示：")
# 进行银行操作
account1.deposit(500)
account1.withdraw(200)
account1.withdraw(2000)  # 余额不足
account1.deposit(100)

# 打印对账单
account1.print_statement()

print(f"\n当前余额：¥{account1.get_balance()}")

# 尝试直接访问私有属性（会失败）
print("\n10. 私有属性保护测试：")
try:
    print(account1.__balance)  # 这会报错
except AttributeError as e:
    print(f"无法直接访问私有属性：{e}")

print("\n=== 示例1完成 ===")
print("\n💡 学到了什么：")
print("1. 如何定义类和创建对象")
print("2. 如何使用构造方法__init__初始化对象")
print("3. 如何定义和调用方法")
print("4. 如何使用私有属性保护数据")
print("5. 对象状态的管理和修改")