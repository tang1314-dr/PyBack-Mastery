# 待办事项管理器 - 项目脚手架
# TODO: 实现待办事项管理器的功能

def main():
    """主程序入口"""
    # TODO: 实现主程序逻辑
    print("欢迎使用待办事项管理器！")
    
    # TODO: 实现菜单循环
    while True:
        print("\n请选择操作：")
        print("1. 查看所有任务")
        print("2. 添加任务")
        print("3. 删除任务")
        print("4. 标记任务完成")
        print("5. 退出")
        
        choice = input("请输入选择 (1-5): ")
        
        if choice == '1':
            # TODO: 实现查看任务功能
            pass
        elif choice == '2':
            # TODO: 实现添加任务功能
            pass
        elif choice == '3':
            # TODO: 实现删除任务功能
            pass
        elif choice == '4':
            # TODO: 实现标记完成功能
            pass
        elif choice == '5':
            print("再见！")
            break
        else:
            print("无效选择，请重新输入。")

# TODO: 实现以下函数
def show_tasks():
    """显示所有任务"""
    pass

def add_task():
    """添加新任务"""
    pass

def delete_task():
    """删除任务"""
    pass

def complete_task():
    """标记任务完成"""
    pass

if __name__ == "__main__":
    main()