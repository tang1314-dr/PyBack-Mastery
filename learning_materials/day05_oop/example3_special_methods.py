#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
第5天示例3：特殊方法（魔法方法）

这个示例演示了：
1. 常用的特殊方法（魔法方法）
2. __str__ 和 __repr__ 的区别
3. 运算符重载
4. 容器类型的特殊方法
5. 上下文管理器
"""

print("=== 第5天示例3：特殊方法（魔法方法） ===\n")

# 1. 基础特殊方法
class Book:
    """图书类 - 演示基础特殊方法"""
    
    def __init__(self, title, author, pages, price):
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price
    
    def __str__(self):
        """用户友好的字符串表示"""
        return f"《{self.title}》 - {self.author}"
    
    def __repr__(self):
        """开发者友好的字符串表示"""
        return f"Book('{self.title}', '{self.author}', {self.pages}, {self.price})"
    
    def __len__(self):
        """返回页数"""
        return self.pages
    
    def __eq__(self, other):
        """相等比较"""
        if isinstance(other, Book):
            return (self.title == other.title and 
                   self.author == other.author)
        return False
    
    def __lt__(self, other):
        """小于比较（按价格）"""
        if isinstance(other, Book):
            return self.price < other.price
        return NotImplemented
    
    def __le__(self, other):
        """小于等于比较"""
        if isinstance(other, Book):
            return self.price <= other.price
        return NotImplemented
    
    def __gt__(self, other):
        """大于比较"""
        if isinstance(other, Book):
            return self.price > other.price
        return NotImplemented
    
    def __ge__(self, other):
        """大于等于比较"""
        if isinstance(other, Book):
            return self.price >= other.price
        return NotImplemented

print("1. 基础特殊方法演示：")
# 创建图书对象
book1 = Book("Python编程", "张三", 300, 59.9)
book2 = Book("Java编程", "李四", 400, 69.9)
book3 = Book("Python编程", "张三", 300, 59.9)

print(f"book1: {book1}")  # 调用 __str__
print(f"repr(book1): {repr(book1)}")  # 调用 __repr__
print(f"len(book1): {len(book1)} 页")  # 调用 __len__

print(f"\nbook1 == book2: {book1 == book2}")  # 调用 __eq__
print(f"book1 == book3: {book1 == book3}")
print(f"book1 < book2: {book1 < book2}")    # 调用 __lt__
print(f"book1 > book2: {book1 > book2}")    # 调用 __gt__

print("\n" + "="*50)

# 2. 运算符重载
class Vector:
    """向量类 - 演示运算符重载"""
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __add__(self, other):
        """向量加法"""
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented
    
    def __sub__(self, other):
        """向量减法"""
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented
    
    def __mul__(self, scalar):
        """向量数乘"""
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented
    
    def __rmul__(self, scalar):
        """右乘（支持 scalar * vector）"""
        return self.__mul__(scalar)
    
    def __truediv__(self, scalar):
        """向量除法"""
        if isinstance(scalar, (int, float)) and scalar != 0:
            return Vector(self.x / scalar, self.y / scalar)
        return NotImplemented
    
    def __abs__(self):
        """向量的模长"""
        return (self.x ** 2 + self.y ** 2) ** 0.5
    
    def __eq__(self, other):
        """向量相等比较"""
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return False
    
    def __neg__(self):
        """向量取负"""
        return Vector(-self.x, -self.y)

print("\n2. 运算符重载演示：")
# 创建向量对象
v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(f"v1 = {v1}")
print(f"v2 = {v2}")

print(f"\nv1 + v2 = {v1 + v2}")  # 调用 __add__
print(f"v1 - v2 = {v1 - v2}")   # 调用 __sub__
print(f"v1 * 2 = {v1 * 2}")     # 调用 __mul__
print(f"3 * v1 = {3 * v1}")     # 调用 __rmul__
print(f"v1 / 2 = {v1 / 2}")     # 调用 __truediv__
print(f"|v1| = {abs(v1):.2f}")  # 调用 __abs__
print(f"-v1 = {-v1}")           # 调用 __neg__

print("\n" + "="*50)

# 3. 容器类型的特殊方法
class Playlist:
    """播放列表类 - 演示容器特殊方法"""
    
    def __init__(self, name):
        self.name = name
        self.songs = []
    
    def __str__(self):
        return f"播放列表：{self.name} ({len(self.songs)} 首歌)"
    
    def __len__(self):
        """返回歌曲数量"""
        return len(self.songs)
    
    def __getitem__(self, index):
        """支持索引访问"""
        return self.songs[index]
    
    def __setitem__(self, index, value):
        """支持索引赋值"""
        self.songs[index] = value
    
    def __delitem__(self, index):
        """支持删除操作"""
        del self.songs[index]
    
    def __contains__(self, song):
        """支持 in 操作符"""
        return song in self.songs
    
    def __iter__(self):
        """支持迭代"""
        return iter(self.songs)
    
    def __bool__(self):
        """支持布尔值转换"""
        return len(self.songs) > 0
    
    def add_song(self, song):
        """添加歌曲"""
        self.songs.append(song)
        print(f"添加歌曲：{song}")
    
    def remove_song(self, song):
        """移除歌曲"""
        if song in self.songs:
            self.songs.remove(song)
            print(f"移除歌曲：{song}")
        else:
            print(f"歌曲 {song} 不在播放列表中")

print("\n3. 容器特殊方法演示：")
# 创建播放列表
playlist = Playlist("我的最爱")

# 添加歌曲
playlist.add_song("稻香")
playlist.add_song("青花瓷")
playlist.add_song("夜曲")

print(f"\n{playlist}")
print(f"歌曲数量：{len(playlist)}")  # 调用 __len__

print(f"\n第一首歌：{playlist[0]}")   # 调用 __getitem__
playlist[1] = "菊花台"                # 调用 __setitem__
print(f"修改后第二首歌：{playlist[1]}")

print(f"\n'稻香' 在播放列表中：{'稻香' in playlist}")  # 调用 __contains__
print(f"'告白气球' 在播放列表中：{'告白气球' in playlist}")

print("\n遍历播放列表：")  # 调用 __iter__
for i, song in enumerate(playlist, 1):
    print(f"{i}. {song}")

print(f"\n播放列表是否为空：{not playlist}")  # 调用 __bool__

del playlist[0]  # 调用 __delitem__
print(f"删除第一首歌后：{playlist}")

print("\n" + "="*50)

# 4. 上下文管理器
class FileManager:
    """文件管理器 - 演示上下文管理器"""
    
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        """进入上下文"""
        print(f"打开文件：{self.filename}")
        self.file = open(self.filename, self.mode, encoding='utf-8')
        return self.file
    
    def __exit__(self, exc_type, exc_value, traceback):
        """退出上下文"""
        if self.file:
            print(f"关闭文件：{self.filename}")
            self.file.close()
        
        if exc_type:
            print(f"发生异常：{exc_type.__name__}: {exc_value}")
            return False  # 不抑制异常
        return True

class Timer:
    """计时器 - 另一个上下文管理器示例"""
    
    def __init__(self, name="操作"):
        self.name = name
        self.start_time = None
    
    def __enter__(self):
        import time
        self.start_time = time.time()
        print(f"开始计时：{self.name}")
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        import time
        end_time = time.time()
        duration = end_time - self.start_time
        print(f"结束计时：{self.name}，耗时 {duration:.4f} 秒")

print("\n4. 上下文管理器演示：")

# 使用文件管理器
print("文件操作演示：")
try:
    with FileManager("test.txt", "w") as f:
        f.write("Hello, World!\n")
        f.write("这是一个测试文件。\n")
    
    with FileManager("test.txt", "r") as f:
        content = f.read()
        print(f"文件内容：\n{content}")
except Exception as e:
    print(f"文件操作出错：{e}")

# 使用计时器
print("\n计时器演示：")
with Timer("数据处理"):
    # 模拟一些耗时操作
    import time
    time.sleep(0.1)
    total = sum(range(1000000))
    print(f"计算结果：{total}")

print("\n" + "="*50)

# 5. 综合示例：银行账户类
class BankAccount:
    """银行账户类 - 综合特殊方法演示"""
    
    def __init__(self, account_number, holder_name, initial_balance=0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.__balance = initial_balance
        self.transactions = []
    
    def __str__(self):
        return f"账户 {self.account_number} ({self.holder_name}): ¥{self.__balance:.2f}"
    
    def __repr__(self):
        return f"BankAccount('{self.account_number}', '{self.holder_name}', {self.__balance})"
    
    def __eq__(self, other):
        """账户相等比较（按账号）"""
        if isinstance(other, BankAccount):
            return self.account_number == other.account_number
        return False
    
    def __lt__(self, other):
        """账户比较（按余额）"""
        if isinstance(other, BankAccount):
            return self.__balance < other.__balance
        return NotImplemented
    
    def __add__(self, amount):
        """存款操作"""
        if isinstance(amount, (int, float)) and amount > 0:
            self.__balance += amount
            self.transactions.append(f"存款 ¥{amount:.2f}")
            return self
        raise ValueError("存款金额必须为正数")
    
    def __sub__(self, amount):
        """取款操作"""
        if isinstance(amount, (int, float)) and amount > 0:
            if amount <= self.__balance:
                self.__balance -= amount
                self.transactions.append(f"取款 ¥{amount:.2f}")
                return self
            else:
                raise ValueError("余额不足")
        raise ValueError("取款金额必须为正数")
    
    def __len__(self):
        """返回交易记录数量"""
        return len(self.transactions)
    
    def __bool__(self):
        """账户是否有余额"""
        return self.__balance > 0
    
    def __getitem__(self, index):
        """获取交易记录"""
        return self.transactions[index]
    
    def __contains__(self, transaction_type):
        """检查是否包含某类型交易"""
        return any(transaction_type in trans for trans in self.transactions)
    
    def get_balance(self):
        """获取余额"""
        return self.__balance

print("\n5. 综合示例：银行账户类")
# 创建银行账户
account1 = BankAccount("123456", "张三", 1000)
account2 = BankAccount("789012", "李四", 500)

print(f"account1: {account1}")
print(f"account2: {account2}")

# 使用重载的运算符
account1 + 500  # 存款
account1 - 200  # 取款

print(f"\n操作后 account1: {account1}")
print(f"交易记录数量：{len(account1)}")
print(f"账户是否有余额：{bool(account1)}")

print(f"\n账户比较：account1 > account2: {account1 > account2}")

print("\n交易记录：")
for i in range(len(account1)):
    print(f"{i+1}. {account1[i]}")

print(f"\n是否有存款记录：{'存款' in account1}")
print(f"是否有转账记录：{'转账' in account1}")

# 清理测试文件
import os
if os.path.exists("test.txt"):
    os.remove("test.txt")

print("\n=== 示例3完成 ===")
print("\n💡 学到了什么：")
print("1. 常用特殊方法的使用")
print("2. __str__ 和 __repr__ 的区别")
print("3. 运算符重载的实现")
print("4. 容器类型特殊方法")
print("5. 上下文管理器的实现和使用")