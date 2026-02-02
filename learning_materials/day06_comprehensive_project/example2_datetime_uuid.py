#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
示例2：日期时间处理和UUID生成

这个程序展示如何使用datetime模块处理日期时间，以及如何生成唯一标识符
学习目标：
- 掌握datetime模块的基本使用
- 学会日期时间的格式化和计算
- 理解UUID的概念和生成方法
- 学会处理时间相关的业务逻辑
"""

from datetime import datetime, timedelta, date
import uuid
import time

print("=== 日期时间处理和UUID生成示例 ===\n")

# 1. 基本日期时间操作
print("1. 基本日期时间操作：")
now = datetime.now()
today = date.today()

print(f"当前日期时间：{now}")
print(f"今天日期：{today}")
print(f"当前年份：{now.year}")
print(f"当前月份：{now.month}")
print(f"当前日期：{now.day}")
print(f"当前小时：{now.hour}")
print(f"当前分钟：{now.minute}")
print()

# 2. 日期时间格式化
print("2. 日期时间格式化：")
print(f"标准格式：{now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"中文格式：{now.strftime('%Y年%m月%d日 %H时%M分')}")
print(f"简短格式：{now.strftime('%m/%d %H:%M')}")
print(f"ISO格式：{now.isoformat()}")
print()

# 3. 日期时间计算
print("3. 日期时间计算：")
tomorrow = now + timedelta(days=1)
next_week = now + timedelta(weeks=1)
one_hour_later = now + timedelta(hours=1)
thirty_minutes_ago = now - timedelta(minutes=30)

print(f"明天：{tomorrow.strftime('%Y-%m-%d %H:%M')}")
print(f"下周：{next_week.strftime('%Y-%m-%d %H:%M')}")
print(f"一小时后：{one_hour_later.strftime('%H:%M')}")
print(f"30分钟前：{thirty_minutes_ago.strftime('%H:%M')}")
print()

# 4. 日期比较
print("4. 日期比较：")
deadline = datetime(2024, 12, 31, 23, 59, 59)
print(f"截止日期：{deadline.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"是否已过期：{now > deadline}")

days_until_deadline = (deadline - now).days
if days_until_deadline > 0:
    print(f"距离截止还有：{days_until_deadline} 天")
elif days_until_deadline == 0:
    print("今天就是截止日期！")
else:
    print(f"已过期：{abs(days_until_deadline)} 天")
print()

# 5. UUID生成
print("5. UUID生成：")
print("生成5个不同的UUID：")
for i in range(5):
    unique_id = uuid.uuid4()
    short_id = str(unique_id)[:8]  # 取前8位作为短ID
    print(f"  完整UUID：{unique_id}")
    print(f"  短ID：{short_id}")
    print()

# 6. 实际应用：事件记录系统
class Event:
    """事件类"""
    def __init__(self, title, description=""):
        self.id = str(uuid.uuid4())[:8]
        self.title = title
        self.description = description
        self.created_at = datetime.now()
        self.scheduled_at = None
        self.completed_at = None
    
    def schedule(self, days_from_now=0, hours_from_now=0):
        """安排事件时间"""
        self.scheduled_at = datetime.now() + timedelta(days=days_from_now, hours=hours_from_now)
        print(f"📅 事件 '{self.title}' 已安排在：{self.scheduled_at.strftime('%Y-%m-%d %H:%M')}")
    
    def complete(self):
        """完成事件"""
        self.completed_at = datetime.now()
        print(f"✅ 事件 '{self.title}' 已完成")
    
    def is_overdue(self):
        """检查是否过期"""
        if not self.scheduled_at or self.completed_at:
            return False
        return datetime.now() > self.scheduled_at
    
    def time_until_due(self):
        """计算距离截止时间"""
        if not self.scheduled_at or self.completed_at:
            return None
        
        time_diff = self.scheduled_at - datetime.now()
        if time_diff.total_seconds() < 0:
            return f"已过期 {abs(time_diff.days)} 天"
        elif time_diff.days > 0:
            return f"{time_diff.days} 天后"
        elif time_diff.seconds > 3600:
            hours = time_diff.seconds // 3600
            return f"{hours} 小时后"
        else:
            minutes = time_diff.seconds // 60
            return f"{minutes} 分钟后"
    
    def __str__(self):
        status = ""
        if self.completed_at:
            status = f"✅ 已完成 ({self.completed_at.strftime('%m-%d %H:%M')})"
        elif self.is_overdue():
            status = "⚠️ 已过期"
        elif self.scheduled_at:
            status = f"📅 {self.time_until_due()}"
        else:
            status = "📝 未安排"
        
        return f"[{self.id}] {self.title} - {status}"

# 7. 事件管理示例
print("6. 事件管理示例：")
events = [
    Event("团队会议", "讨论项目进度"),
    Event("代码审查", "审查新功能代码"),
    Event("客户演示", "向客户展示产品"),
    Event("文档更新", "更新API文档")
]

# 安排事件
events[0].schedule(days_from_now=1, hours_from_now=2)  # 明天2小时后
events[1].schedule(hours_from_now=3)  # 3小时后
events[2].schedule(days_from_now=3)  # 3天后
events[3].schedule(days_from_now=-1)  # 昨天（模拟过期）

print("\n当前事件列表：")
for event in events:
    print(f"  {event}")

# 完成一个事件
print(f"\n完成事件：")
events[1].complete()

print("\n更新后的事件列表：")
for event in events:
    print(f"  {event}")

# 8. 时间戳和性能测量
print(f"\n7. 时间戳和性能测量：")
start_time = time.time()
time.sleep(0.1)  # 模拟一些工作
end_time = time.time()

execution_time = end_time - start_time
print(f"操作耗时：{execution_time:.3f} 秒")

# 使用datetime进行更精确的时间测量
start_datetime = datetime.now()
# 模拟一些计算工作
result = sum(i**2 for i in range(10000))
end_datetime = datetime.now()

duration = end_datetime - start_datetime
print(f"计算耗时：{duration.total_seconds():.6f} 秒")
print(f"计算结果：{result}")

print("\n=== 日期时间和UUID示例完成 ===")