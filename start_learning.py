#!/usr/bin/env python3
"""
Python后端学习计划 - 交互式学习工具

使用这个脚本开始你的Python后端学习之旅！
"""

import os
from src.learning_plan_manager import LearningPlanManager
from src.progress_tracker import ProgressTracker


def clear_screen():
    """清屏"""
    os.system('clear' if os.name != 'nt' else 'cls')


def print_header(title):
    """打印标题"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def show_main_menu():
    """显示主菜单"""
    print_header("🎓 PyBack Mastery - Python后端学习精进")
    print("1. 📚 查看所有学习模块")
    print("2. 📖 查看模块详情")
    print("3. 📊 查看学习进度")
    print("4. ✅ 标记模块完成")
    print("5. 🚀 查看可学习的模块")
    print("6. 💡 学习建议")
    print("0. 🚪 退出")
    print()


def list_modules(manager, tracker):
    """列出所有模块"""
    print_header("📚 所有学习模块")
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    for module in modules:
        status = "✅" if module.id in completed else "⏳"
        print(f"{status} {module.order}. {module.title}")
        print(f"   ⏱️  {module.estimated_hours}小时")
        print(f"   📝 {module.description[:60]}...")
        
        if module.prerequisites:
            prereq_titles = [manager.get_module(p).title for p in module.prerequisites]
            print(f"   🔗 依赖: {', '.join(prereq_titles)}")
        print()


def show_module_details(manager, tracker):
    """显示模块详情"""
    modules = manager.get_all_modules()
    
    print_header("📖 选择要查看的模块")
    for i, module in enumerate(modules, 1):
        print(f"{i}. {module.title}")
    
    try:
        choice = int(input("\n请输入模块编号 (0返回): "))
        if choice == 0:
            return
        
        if 1 <= choice <= len(modules):
            module = modules[choice - 1]
            display_module_content(module, manager, tracker)
        else:
            print("❌ 无效的选择")
            input("\n按回车继续...")
    except ValueError:
        print("❌ 请输入有效的数字")
        input("\n按回车继续...")


def display_module_content(module, manager, tracker):
    """显示模块内容"""
    clear_screen()
    print_header(f"📖 {module.title}")
    
    # 检查是否可以学习
    completed = tracker.get_completed_modules()
    can_access, message = manager.can_access_module(module.id, completed)
    
    if module.id in completed:
        print("✅ 状态: 已完成\n")
    elif not can_access:
        print(f"🔒 状态: 未解锁 - {message}\n")
    else:
        print("🚀 状态: 可以开始学习\n")
    
    print(f"📝 描述: {module.description}")
    print(f"⏱️  预计学习时间: {module.estimated_hours}小时\n")
    
    print("🎯 学习目标:")
    for i, obj in enumerate(module.learning_objectives, 1):
        print(f"  {i}. {obj}")
    
    print("\n💡 知识点:")
    for topic in module.topics:
        print(f"  {topic.order}. {topic.title}")
    
    print("\n💻 代码示例:")
    for example in module.code_examples:
        print(f"  • {example.title}")
    
    print("\n🎯 练习项目:")
    for project in module.practice_projects:
        print(f"  • {project.title} (难度: {project.difficulty}, {project.estimated_hours}小时)")
    
    input("\n按回车继续...")


def show_progress(manager, tracker):
    """显示学习进度"""
    print_header("📊 学习进度")
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    progress = tracker.get_overall_progress(len(modules))
    
    # 进度条
    bar_length = 50
    filled = int(bar_length * progress / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"整体进度: [{bar}] {progress:.1f}%\n")
    
    print(f"总模块数: {len(modules)}")
    print(f"已完成: {len(completed)}")
    print(f"剩余: {len(modules) - len(completed)}\n")
    
    print("模块状态:")
    for module in modules:
        module_progress = tracker.get_module_progress(module.id)
        
        if module_progress.status == "completed":
            status = "✅ 已完成"
        elif module_progress.status == "in_progress":
            status = "🔄 进行中"
        else:
            status = "⏳ 未开始"
        
        print(f"  {status} - {module.title}")
        
        if module_progress.completed_projects:
            print(f"           已完成 {len(module_progress.completed_projects)} 个练习项目")
    
    input("\n按回车继续...")


def mark_module_complete(manager, tracker):
    """标记模块完成"""
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    print_header("✅ 标记模块完成")
    
    incomplete_modules = [m for m in modules if m.id not in completed]
    
    if not incomplete_modules:
        print("🎉 恭喜！你已经完成了所有模块！")
        input("\n按回车继续...")
        return
    
    print("选择要标记为完成的模块:\n")
    for i, module in enumerate(incomplete_modules, 1):
        print(f"{i}. {module.title}")
    
    try:
        choice = int(input("\n请输入模块编号 (0返回): "))
        if choice == 0:
            return
        
        if 1 <= choice <= len(incomplete_modules):
            module = incomplete_modules[choice - 1]
            
            # 检查前置依赖
            can_access, message = manager.can_access_module(module.id, completed)
            if not can_access:
                print(f"\n⚠️  警告: {message}")
                confirm = input("仍然要标记为完成吗？(y/n): ")
                if confirm.lower() != 'y':
                    return
            
            tracker.mark_module_complete(module.id)
            tracker.save_progress()
            print(f"\n✅ 已标记 '{module.title}' 为完成！")
        else:
            print("❌ 无效的选择")
    except ValueError:
        print("❌ 请输入有效的数字")
    
    input("\n按回车继续...")


def show_available_modules(manager, tracker):
    """显示可学习的模块"""
    print_header("🚀 可以学习的模块")
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    available = []
    locked = []
    
    for module in modules:
        if module.id in completed:
            continue
        
        can_access, message = manager.can_access_module(module.id, completed)
        if can_access:
            available.append(module)
        else:
            locked.append((module, message))
    
    if available:
        print("✅ 可以开始学习的模块:\n")
        for module in available:
            print(f"  • {module.title}")
            print(f"    ⏱️  预计时间: {module.estimated_hours}小时")
            print(f"    📝 {module.description[:60]}...")
            print()
    else:
        print("暂无可学习的新模块\n")
    
    if locked:
        print("🔒 需要完成前置依赖的模块:\n")
        for module, message in locked:
            print(f"  • {module.title}")
            print(f"    ⚠️  {message}")
            print()
    
    input("按回车继续...")


def show_learning_tips(manager, tracker):
    """显示学习建议"""
    print_header("💡 学习建议")
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    if not completed:
        print("🎯 建议从第一个模块开始:")
        first_module = modules[0]
        print(f"\n  📚 {first_module.title}")
        print(f"  ⏱️  预计时间: {first_module.estimated_hours}小时")
        print(f"  📝 {first_module.description}")
        print("\n这个模块没有前置依赖，适合零基础学习者。")
    else:
        # 找到下一个可学习的模块
        next_modules = []
        for module in modules:
            if module.id not in completed:
                can_access, _ = manager.can_access_module(module.id, completed)
                if can_access:
                    next_modules.append(module)
        
        if next_modules:
            print("🎯 建议继续学习以下模块:\n")
            for module in next_modules:
                print(f"  📚 {module.title}")
                print(f"  ⏱️  预计时间: {module.estimated_hours}小时")
                print(f"  📝 {module.description}")
                print()
        else:
            print("🎉 恭喜！你已经完成了所有可学习的模块！")
    
    print("\n📖 学习建议:")
    print("  1. 按照模块顺序学习，确保掌握前置知识")
    print("  2. 认真完成每个模块的练习项目")
    print("  3. 多动手实践，理论结合实际")
    print("  4. 遇到问题及时查阅文档和资料")
    print("  5. 定期复习已学内容，巩固知识")
    
    input("\n按回车继续...")


def main():
    """主函数"""
    # 初始化
    manager = LearningPlanManager("data/learning_plan.json")
    manager.load_modules()
    
    tracker = ProgressTracker("data/my_progress.json")
    tracker.load_progress()
    
    while True:
        clear_screen()
        show_main_menu()
        
        try:
            choice = input("请选择操作 (0-6): ").strip()
            
            if choice == "0":
                print("\n👋 再见！祝你学习愉快！")
                break
            elif choice == "1":
                clear_screen()
                list_modules(manager, tracker)
                input("\n按回车继续...")
            elif choice == "2":
                clear_screen()
                show_module_details(manager, tracker)
            elif choice == "3":
                clear_screen()
                show_progress(manager, tracker)
            elif choice == "4":
                clear_screen()
                mark_module_complete(manager, tracker)
            elif choice == "5":
                clear_screen()
                show_available_modules(manager, tracker)
            elif choice == "6":
                clear_screen()
                show_learning_tips(manager, tracker)
            else:
                print("❌ 无效的选择，请重试")
                input("\n按回车继续...")
        except KeyboardInterrupt:
            print("\n\n👋 再见！祝你学习愉快！")
            break
        except Exception as e:
            print(f"\n❌ 发生错误: {e}")
            input("\n按回车继续...")


if __name__ == "__main__":
    main()
