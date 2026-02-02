#!/usr/bin/env python3
"""
Python后端学习计划 - 演示脚本

这个脚本展示了如何使用学习计划系统的核心功能。
"""

from src.learning_plan_manager import LearningPlanManager
from src.progress_tracker import ProgressTracker


def print_separator(char="=", length=70):
    """打印分隔线"""
    print(char * length)


def display_modules(manager):
    """显示所有学习模块"""
    print_separator()
    print("📚 Python后端学习计划 - 所有模块")
    print_separator()
    
    modules = manager.get_all_modules()
    for module in modules:
        print(f"\n{module.order}. {module.title}")
        print(f"   📝 {module.description}")
        print(f"   ⏱️  预计学习时间: {module.estimated_hours}小时")
        
        if module.prerequisites:
            prereq_titles = []
            for prereq_id in module.prerequisites:
                prereq = manager.get_module(prereq_id)
                if prereq:
                    prereq_titles.append(prereq.title)
            print(f"   🔗 前置依赖: {', '.join(prereq_titles)}")
        else:
            print(f"   🔗 前置依赖: 无")
        
        print(f"   📖 学习目标数: {len(module.learning_objectives)}")
        print(f"   💡 知识点数: {len(module.topics)}")
        print(f"   💻 代码示例数: {len(module.code_examples)}")
        print(f"   🎯 练习项目数: {len(module.practice_projects)}")


def display_module_details(manager, module_id):
    """显示模块详细信息"""
    module = manager.get_module(module_id)
    if not module:
        print(f"❌ 模块不存在: {module_id}")
        return
    
    print_separator()
    print(f"📖 模块详情: {module.title}")
    print_separator()
    
    print(f"\n描述: {module.description}")
    print(f"预计学习时间: {module.estimated_hours}小时")
    
    print("\n🎯 学习目标:")
    for i, obj in enumerate(module.learning_objectives, 1):
        print(f"  {i}. {obj}")
    
    print("\n💡 知识点:")
    for topic in module.topics:
        print(f"  {topic.order}. {topic.title}")
        print(f"     {topic.content}")
    
    print("\n💻 代码示例:")
    for example in module.code_examples:
        print(f"  • {example.title}")
        print(f"    {example.description}")
        if example.dependencies:
            print(f"    依赖: {', '.join(example.dependencies)}")
    
    print("\n🎯 练习项目:")
    for project in module.practice_projects:
        print(f"  • {project.title} (难度: {project.difficulty})")
        print(f"    {project.description}")
        print(f"    预计时间: {project.estimated_hours}小时")
        print(f"    技术标签: {', '.join(project.tags)}")


def simulate_learning_progress(manager, tracker):
    """模拟学习进度"""
    print_separator()
    print("🎓 模拟学习进度")
    print_separator()
    
    # 完成模块1
    print("\n✅ 完成模块1: Python基础")
    tracker.mark_module_complete("module-01-python-basics")
    
    # 完成模块2的一个项目
    print("✅ 完成模块2的练习项目")
    tracker.mark_project_complete("module-02-web-framework", "project-02-01")
    
    # 保存进度
    tracker.save_progress()
    print("💾 进度已保存")


def display_progress(manager, tracker):
    """显示学习进度"""
    print_separator()
    print("📊 学习进度报告")
    print_separator()
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    print(f"\n总模块数: {len(modules)}")
    print(f"已完成: {len(completed)}")
    print(f"进行中: {len([m for m in modules if m.id not in completed and tracker.get_module_progress(m.id).status == 'in_progress'])}")
    print(f"未开始: {len([m for m in modules if tracker.get_module_progress(m.id).status == 'not_started'])}")
    
    progress = tracker.get_overall_progress(len(modules))
    print(f"\n整体进度: {progress:.1f}%")
    
    # 显示进度条
    bar_length = 50
    filled = int(bar_length * progress / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"[{bar}] {progress:.1f}%")
    
    print("\n模块状态:")
    for module in modules:
        module_progress = tracker.get_module_progress(module.id)
        
        if module_progress.status == "completed":
            status_icon = "✅"
            status_text = "已完成"
        elif module_progress.status == "in_progress":
            status_icon = "🔄"
            status_text = "进行中"
        else:
            status_icon = "⏳"
            status_text = "未开始"
        
        print(f"  {status_icon} {module.title} - {status_text}")
        
        # 显示已完成的项目
        if module_progress.completed_projects:
            print(f"     已完成项目: {len(module_progress.completed_projects)}")


def check_next_available_modules(manager, tracker):
    """检查可以学习的下一个模块"""
    print_separator()
    print("🚀 可以学习的模块")
    print_separator()
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    available_modules = []
    locked_modules = []
    
    for module in modules:
        if module.id in completed:
            continue
        
        can_access, message = manager.can_access_module(module.id, completed)
        if can_access:
            available_modules.append(module)
        else:
            locked_modules.append((module, message))
    
    if available_modules:
        print("\n✅ 可以开始学习:")
        for module in available_modules:
            print(f"  • {module.title} ({module.estimated_hours}小时)")
    else:
        print("\n暂无可学习的新模块")
    
    if locked_modules:
        print("\n🔒 需要完成前置依赖:")
        for module, message in locked_modules:
            print(f"  • {module.title}")
            print(f"    {message}")


def main():
    """主函数"""
    print("\n" + "=" * 70)
    print(" " * 15 + "Python后端学习计划系统演示")
    print("=" * 70)
    
    # 初始化管理器
    print("\n📂 加载学习计划数据...")
    manager = LearningPlanManager("data/learning_plan.json")
    manager.load_modules()
    print("✅ 学习计划加载成功！")
    
    # 初始化进度跟踪器
    print("\n📊 初始化进度跟踪器...")
    tracker = ProgressTracker("data/demo_progress.json")
    tracker.load_progress()
    print("✅ 进度跟踪器初始化成功！")
    
    # 1. 显示所有模块
    print("\n")
    display_modules(manager)
    
    # 2. 显示第一个模块的详细信息
    print("\n")
    display_module_details(manager, "module-01-python-basics")
    
    # 3. 模拟学习进度
    print("\n")
    simulate_learning_progress(manager, tracker)
    
    # 4. 显示学习进度
    print("\n")
    display_progress(manager, tracker)
    
    # 5. 检查可以学习的下一个模块
    print("\n")
    check_next_available_modules(manager, tracker)
    
    print("\n" + "=" * 70)
    print("演示完成！查看 QUICKSTART.md 了解更多使用方法。")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
