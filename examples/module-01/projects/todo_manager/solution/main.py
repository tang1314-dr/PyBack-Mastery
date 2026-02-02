# 待办事项管理器 - 参考实现

# 全局任务列表
tasks = []

def main():
    """主程序入口"""
    print("欢迎使用待办事项管理器！")
    
    while True:
        print("\n请选择操作：")
        print("1. 查看所有任务")
        print("2. 添加任务")
        print("3. 删除任务")
        print("4. 标记任务完成")
        print("5. 退出")
        
        choice = input("请输入选择 (1-5): ").strip()
        
        if choice == '1':
            show_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            complete_task()
        elif choice == '5':
            print("再见！")
            break
        else:
            print("无效选择，请重新输入。")

def show_tasks():
    """显示所有任务"""
    if not tasks:
        print("暂无任务。")
        return
    
    print("\n当前任务列表：")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task['completed'] else "○"
        print(f"{i}. [{status}] {task['content']}")

def add_task():
    """添加新任务"""
    content = input("请输入任务内容: ").strip()
    
    if not content:
        print("任务内容不能为空！")
        return
    
    task = {
        'content': content,
        'completed': False
    }
    tasks.append(task)
    print(f"任务 '{content}' 已添加。")

def delete_task():
    """删除任务"""
    if not tasks:
        print("暂无任务可删除。")
        return
    
    show_tasks()
    
    try:
        index = int(input("请输入要删除的任务编号: ")) - 1
        if 0 <= index < len(tasks):
            removed_task = tasks.pop(index)
            print(f"任务 '{removed_task['content']}' 已删除。")
        else:
            print("无效的任务编号！")
    except ValueError:
        print("请输入有效的数字！")

def complete_task():
    """标记任务完成"""
    if not tasks:
        print("暂无任务可标记。")
        return
    
    show_tasks()
    
    try:
        index = int(input("请输入要标记完成的任务编号: ")) - 1
        if 0 <= index < len(tasks):
            if tasks[index]['completed']:
                print("该任务已经完成了！")
            else:
                tasks[index]['completed'] = True
                print(f"任务 '{tasks[index]['content']}' 已标记为完成。")
        else:
            print("无效的任务编号！")
    except ValueError:
        print("请输入有效的数字！")

if __name__ == "__main__":
    main()