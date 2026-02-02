#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第5天示例2：继承和多态

这个示例演示了：
1. 类的继承机制
2. 方法重写（Override）
3. super()的使用
4. 多态的概念
5. 抽象基类的使用
"""

print("=== 第5天示例2：继承和多态 ===\n")

# 1. 基础继承示例
class Animal:
    """动物基类"""
    
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.energy = 100
        print(f"创建了动物：{name}（{species}）")
    
    def eat(self, food):
        """吃东西"""
        self.energy += 10
        print(f"{self.name}吃了{food}，能量增加到{self.energy}")
    
    def sleep(self):
        """睡觉"""
        self.energy = 100
        print(f"{self.name}睡了一觉，精力充沛！")
    
    def make_sound(self):
        """发出声音 - 抽象方法，子类需要重写"""
        print(f"{self.name}发出了声音")
    
    def move(self):
        """移动 - 抽象方法，子类需要重写"""
        if self.energy > 0:
            self.energy -= 5
            print(f"{self.name}移动了，剩余能量：{self.energy}")
        else:
            print(f"{self.name}太累了，需要休息")

class Dog(Animal):
    """狗类 - 继承自Animal"""
    
    def __init__(self, name, breed):
        # 调用父类构造方法
        super().__init__(name, "犬科")
        self.breed = breed
        self.loyalty = 100
        print(f"这是一只{breed}")
    
    def make_sound(self):
        """重写父类方法"""
        print(f"{self.name}汪汪叫！🐕")
    
    def move(self):
        """重写移动方法"""
        if self.energy > 0:
            self.energy -= 3  # 狗移动消耗较少能量
            print(f"{self.name}快乐地跑着，剩余能量：{self.energy}")
        else:
            print(f"{self.name}累了，趴下休息")
    
    def fetch(self, item):
        """狗特有的方法：捡东西"""
        if self.energy >= 10:
            self.energy -= 10
            print(f"{self.name}捡回了{item}！好狗狗！🎾")
            self.loyalty += 5
        else:
            print(f"{self.name}太累了，不想捡{item}")
    
    def wag_tail(self):
        """摇尾巴"""
        print(f"{self.name}开心地摇尾巴！忠诚度：{self.loyalty}")

class Cat(Animal):
    """猫类 - 继承自Animal"""
    
    def __init__(self, name, color):
        super().__init__(name, "猫科")
        self.color = color
        self.independence = 80
        print(f"这是一只{color}的猫")
    
    def make_sound(self):
        """重写父类方法"""
        print(f"{self.name}喵喵叫～🐱")
    
    def move(self):
        """重写移动方法"""
        if self.energy > 0:
            self.energy -= 2  # 猫移动消耗更少能量
            print(f"{self.name}优雅地走着，剩余能量：{self.energy}")
        else:
            print(f"{self.name}懒洋洋地躺着")
    
    def climb(self):
        """猫特有的方法：爬高"""
        if self.energy >= 15:
            self.energy -= 15
            print(f"{self.name}敏捷地爬到了高处！🌳")
        else:
            print(f"{self.name}没力气爬了")
    
    def purr(self):
        """呼噜声"""
        print(f"{self.name}满足地发出呼噜声～")

class Bird(Animal):
    """鸟类 - 继承自Animal"""
    
    def __init__(self, name, wing_span):
        super().__init__(name, "鸟类")
        self.wing_span = wing_span
        self.can_fly = True
        print(f"这是一只翼展{wing_span}cm的鸟")
    
    def make_sound(self):
        """重写父类方法"""
        print(f"{self.name}啾啾叫！🐦")
    
    def move(self):
        """重写移动方法"""
        if self.can_fly and self.energy >= 8:
            self.energy -= 8
            print(f"{self.name}在天空中飞翔，剩余能量：{self.energy}")
        elif self.energy > 0:
            self.energy -= 3
            print(f"{self.name}在地上跳跃，剩余能量：{self.energy}")
        else:
            print(f"{self.name}累了，停在树枝上休息")
    
    def fly_to(self, destination):
        """飞到某个地方"""
        if self.can_fly and self.energy >= 20:
            self.energy -= 20
            print(f"{self.name}飞到了{destination}！")
        else:
            print(f"{self.name}没有足够的能量飞行")

print("1. 创建不同的动物：")
# 创建不同的动物对象
dog = Dog("旺财", "金毛")
cat = Cat("咪咪", "橘色")
bird = Bird("小黄", 25)

print("\n2. 测试继承的方法：")
# 测试继承的方法
dog.eat("狗粮")
cat.eat("鱼")
bird.eat("虫子")

print("\n3. 测试重写的方法：")
# 测试方法重写
dog.make_sound()
cat.make_sound()
bird.make_sound()

print("\n4. 测试移动方法：")
dog.move()
cat.move()
bird.move()

print("\n5. 测试特有方法：")
# 测试各自特有的方法
dog.fetch("球")
dog.wag_tail()

cat.climb()
cat.purr()

bird.fly_to("南方")

print("\n" + "="*50)

# 2. 多态演示
def animal_show(animals):
    """动物表演 - 演示多态"""
    print("\n🎪 动物表演开始！")
    for animal in animals:
        print(f"\n轮到 {animal.name} 表演：")
        animal.make_sound()  # 多态：不同类型的动物会有不同的叫声
        animal.move()        # 多态：不同类型的动物会有不同的移动方式

print("\n6. 多态演示：")
# 创建动物列表
animals = [dog, cat, bird]
animal_show(animals)

print("\n" + "="*50)

# 3. 更复杂的继承层次
class Vehicle:
    """交通工具基类"""
    
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.speed = 0
        self.is_running = False
    
    def start(self):
        """启动"""
        self.is_running = True
        print(f"{self.brand} {self.model} 启动了")
    
    def stop(self):
        """停止"""
        self.is_running = False
        self.speed = 0
        print(f"{self.brand} {self.model} 停止了")
    
    def accelerate(self, speed_increase):
        """加速 - 抽象方法"""
        if self.is_running:
            self.speed += speed_increase
            print(f"加速到 {self.speed} km/h")
    
    def get_info(self):
        """获取基本信息"""
        return f"{self.year}年 {self.brand} {self.model}"

class Car(Vehicle):
    """汽车类"""
    
    def __init__(self, brand, model, year, fuel_type="汽油"):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
        self.doors = 4
        self.max_speed = 200
    
    def accelerate(self, speed_increase):
        """重写加速方法"""
        if not self.is_running:
            print("请先启动引擎！")
            return
        
        self.speed += speed_increase
        if self.speed > self.max_speed:
            self.speed = self.max_speed
            print(f"已达到最高速度 {self.max_speed} km/h")
        else:
            print(f"汽车加速到 {self.speed} km/h 🚗")
    
    def honk(self):
        """按喇叭"""
        print("嘀嘀！🚗")

class Motorcycle(Vehicle):
    """摩托车类"""
    
    def __init__(self, brand, model, year, engine_size):
        super().__init__(brand, model, year)
        self.engine_size = engine_size
        self.max_speed = 180
    
    def accelerate(self, speed_increase):
        """重写加速方法"""
        if not self.is_running:
            print("请先启动引擎！")
            return
        
        # 摩托车加速更快
        self.speed += speed_increase * 1.5
        if self.speed > self.max_speed:
            self.speed = self.max_speed
            print(f"已达到最高速度 {self.max_speed} km/h")
        else:
            print(f"摩托车快速加速到 {self.speed:.1f} km/h 🏍️")
    
    def wheelie(self):
        """翘头"""
        if self.speed > 30:
            print(f"{self.brand} {self.model} 做了一个帅气的翘头动作！🏍️")
        else:
            print("速度太慢，无法翘头")

class Bicycle(Vehicle):
    """自行车类"""
    
    def __init__(self, brand, model, year, gear_count):
        super().__init__(brand, model, year)
        self.gear_count = gear_count
        self.max_speed = 40
        self.is_running = True  # 自行车不需要启动
    
    def start(self):
        """重写启动方法"""
        print(f"{self.brand} {self.model} 随时可以骑行！")
    
    def accelerate(self, speed_increase):
        """重写加速方法"""
        # 自行车加速较慢
        self.speed += speed_increase * 0.5
        if self.speed > self.max_speed:
            self.speed = self.max_speed
            print(f"已达到最高速度 {self.max_speed} km/h")
        else:
            print(f"自行车加速到 {self.speed:.1f} km/h 🚲")
    
    def ring_bell(self):
        """按铃"""
        print("叮铃铃！🚲")

print("\n7. 交通工具继承演示：")
# 创建不同的交通工具
car = Car("丰田", "卡罗拉", 2023)
motorcycle = Motorcycle("本田", "CBR600", 2022, "600cc")
bicycle = Bicycle("捷安特", "ATX", 2023, 21)

vehicles = [car, motorcycle, bicycle]

print("\n8. 交通工具操作演示：")
for vehicle in vehicles:
    print(f"\n--- {vehicle.get_info()} ---")
    vehicle.start()
    vehicle.accelerate(20)
    vehicle.accelerate(30)
    
    # 调用特有方法
    if isinstance(vehicle, Car):
        vehicle.honk()
    elif isinstance(vehicle, Motorcycle):
        vehicle.wheelie()
    elif isinstance(vehicle, Bicycle):
        vehicle.ring_bell()

print("\n" + "="*50)

# 4. 使用super()的高级示例
class Employee:
    """员工基类"""
    
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        print(f"员工 {name} 入职，工号：{employee_id}")
    
    def work(self):
        """工作"""
        print(f"{self.name} 正在工作")
    
    def get_monthly_pay(self):
        """获取月薪"""
        return self.salary

class Manager(Employee):
    """经理类"""
    
    def __init__(self, name, employee_id, salary, team_size):
        super().__init__(name, employee_id, salary)
        self.team_size = team_size
        self.bonus = 0
        print(f"{name} 是经理，管理 {team_size} 人的团队")
    
    def work(self):
        """重写工作方法"""
        super().work()  # 调用父类方法
        print(f"{self.name} 还在管理团队和制定计划")
    
    def set_bonus(self, bonus):
        """设置奖金"""
        self.bonus = bonus
        print(f"{self.name} 获得奖金：¥{bonus}")
    
    def get_monthly_pay(self):
        """重写月薪计算"""
        base_pay = super().get_monthly_pay()  # 调用父类方法
        return base_pay + self.bonus

class Developer(Employee):
    """开发者类"""
    
    def __init__(self, name, employee_id, salary, programming_languages):
        super().__init__(name, employee_id, salary)
        self.programming_languages = programming_languages
        self.projects_completed = 0
        print(f"{name} 是开发者，掌握：{', '.join(programming_languages)}")
    
    def work(self):
        """重写工作方法"""
        super().work()  # 调用父类方法
        print(f"{self.name} 正在编写代码")
    
    def complete_project(self):
        """完成项目"""
        self.projects_completed += 1
        print(f"{self.name} 完成了第 {self.projects_completed} 个项目！")
    
    def learn_language(self, language):
        """学习新语言"""
        if language not in self.programming_languages:
            self.programming_languages.append(language)
            print(f"{self.name} 学会了 {language}！")

print("\n9. 员工继承演示：")
# 创建员工对象
manager = Manager("张经理", "M001", 15000, 5)
developer = Developer("李程序员", "D001", 12000, ["Python", "JavaScript"])

print("\n10. 员工工作演示：")
manager.work()
developer.work()

print("\n11. 特殊操作演示：")
manager.set_bonus(3000)
developer.complete_project()
developer.learn_language("Go")

print(f"\n{manager.name} 本月收入：¥{manager.get_monthly_pay()}")
print(f"{developer.name} 本月收入：¥{developer.get_monthly_pay()}")

print("\n=== 示例2完成 ===")
print("\n💡 学到了什么：")
print("1. 如何使用继承创建类层次结构")
print("2. 如何重写父类方法")
print("3. 如何使用super()调用父类方法")
print("4. 多态的概念和应用")
print("5. isinstance()的使用")