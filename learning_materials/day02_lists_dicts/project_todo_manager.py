#!/usr/bin/env python3
"""
今天的项目：待办事项管理器

一个简单但功能完整的待办事项管理系统
"""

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
        print("\n📝 暂无待办事项")
        return
    
    print("\n" + "=" * 50)
    print("待办事项列表")
    print("=" * 50)
    
    for i, todo in enumerate(todos, 1):
        status = "✓" if todo["completed"] else " "
        task = todo["task"]
        print(f"{i}. [{status}] {task}")
    
    print("=" * 50)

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
    if total == 0:
        print("\n📊 暂无统计数据")
        return
    
    completed = sum(1 for todo in todos if todo["completed"])
    pending = total - completed
    percentage = (completed / total) * 100 if total > 0 else 0
    
    print("\n" + "=" * 50)
    print("统计信息")
    print("=" * 50)
    print(f"总计: {total} 项")
    print(f"已完成: {completed} 项")
    print(f"待完成: {pending} 项")
    print(f"完成率: {percentage:.1f}%")
    
    # 进度条
    bar_length = 30
    filled = int(bar_length * percentage / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"进度: [{bar}] {percentage:.1f}%")
    print("=" * 50)

def show_completed():
    """显示已完成的事项"""
    completed_todos = [todo for todo in todos if todo["completed"]]
    
    if not completed_todos:
        print("\n✓ 暂无已完成的事项")
        return
    
    print("\n" + "=" * 50)
    print("已完成的事项")
    print("=" * 50)
    for i, todo in enumerate(completed_todos, 1):
        print(f"{i}. ✓ {todo['task']}")
    print("=" * 50)

def show_pending():
    """显示待完成的事项"""
    pending_todos = [todo for todo in todos if not todo["completed"]]
    
    if not pending_todos:
        print("\n🎉 所有事项都已完成！")
        return
    
    print("\n" + "=" * 50)
    print("待完成的事项")
    print("=" * 50)
    for i, todo in enumerate(pending_todos, 1):
        print(f"{i}. ⏳ {todo['task']}")
    print("=" * 50)

# ============ 演示程序 ============

print("=" * 50)
print("待办事项管理器 - 演示")
print("=" * 50)

# 添加一些待办事项
print("\n📝 添加待办事项...")
add_todo("学习Python列表")
add_todo("学习Python字典")
add_todo("完成练习题")
add_todo("做今天的项目")
add_todo("复习今天的内容")

# 显示所有事项
show_todos()

# 完成一些事项
print("\n✅ 完成一些事项...")
complete_todo(0)  # 完成第一项
complete_todo(1)  # 完成第二项

# 再次显示
show_todos()

# 显示统计信息
show_stats()

# 显示已完成的事项
show_completed()

# 显示待完成的事项
show_pending()

# 删除一个事项
print("\n🗑️  删除一个事项...")
delete_todo(2)  # 删除第三项（索引2）

# 最终状态
show_todos()
show_stats()

print("\n" + "=" * 50)
print("演示完成！")
print("=" * 50)

# ============ 交互式版本（可选）============

def interactive_mode():
    """交互式模式"""
    print("\n" + "=" * 50)
    print("进入交互式模式")
    print("=" * 50)
    
    while True:
        print("\n请选择操作:")
        print("1. 添加待办事项")
        print("2. 查看所有事项")
        print("3. 完成事项")
        print("4. 删除事项")
        print("5. 查看统计")
        print("6. 查看已完成")
        print("7. 查看待完成")
        print("0. 退出")
        
        choice = input("\n请输入选项 (0-7): ").strip()
        
        if choice == "1":
            task = input("请输入待办事项: ").strip()
            if task:
                add_todo(task)
            else:
                print("❌ 事项不能为空")
        
        elif choice == "2":
            show_todos()
        
        elif choice == "3":
            show_todos()
            try:
                index = int(input("请输入要完成的事项编号: ")) - 1
                complete_todo(index)
            except ValueError:
                print("❌ 请输入有效的数字")
        
        elif choice == "4":
            show_todos()
            try:
                index = int(input("请输入要删除的事项编号: ")) - 1
                delete_todo(index)
            except ValueError:
                print("❌ 请输入有效的数字")
        
        elif choice == "5":
            show_stats()
        
        elif choice == "6":
            show_completed()
        
        elif choice == "7":
            show_pending()
        
        elif choice == "0":
            print("\n👋 再见！")
            break
        
        else:
            print("❌ 无效的选项，请重试")

# 取消注释下面这行来启动交互式模式
# interactive_mode()
