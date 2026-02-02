#!/usr/bin/env python3
"""
快速开始 - 查看你的学习计划
"""

from src.learning_plan_manager import LearningPlanManager
from src.progress_tracker import ProgressTracker


def main():
    print("\n" + "=" * 70)
    print(" " * 20 + "🎓 Python后端学习计划")
    print("=" * 70 + "\n")
    
    # 加载学习计划
    print("📂 正在加载学习计划...")
    manager = LearningPlanManager("data/learning_plan.json")
    manager.load_modules()
    
    # 初始化进度跟踪
    tracker = ProgressTracker("data/my_progress.json")
    tracker.load_progress()
    
    print("✅ 加载完成！\n")
    
    # 显示学习路径
    print("=" * 70)
    print("📚 你的学习路径")
    print("=" * 70 + "\n")
    
    modules = manager.get_all_modules()
    completed = tracker.get_completed_modules()
    
    for module in modules:
        # 状态图标
        if module.id in completed:
            status = "✅"
            status_text = "已完成"
        else:
            can_access, _ = manager.can_access_module(module.id, completed)
            if can_access:
                status = "🚀"
                status_text = "可以开始"
            else:
                status = "🔒"
                status_text = "未解锁"
        
        print(f"{status} 模块{module.order}: {module.title} ({status_text})")
        print(f"   ⏱️  预计学习时间: {module.estimated_hours}小时")
        print(f"   📝 {module.description}")
        
        if module.prerequisites:
            prereq_titles = [manager.get_module(p).title for p in module.prerequisites]
            print(f"   🔗 前置依赖: {', '.join(prereq_titles)}")
        
        print()
    
    # 显示学习进度
    progress = tracker.get_overall_progress(len(modules))
    print("=" * 70)
    print("📊 学习进度")
    print("=" * 70 + "\n")
    
    bar_length = 50
    filled = int(bar_length * progress / 100)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"[{bar}] {progress:.1f}%")
    print(f"\n已完成: {len(completed)}/{len(modules)} 个模块\n")
    
    # 学习建议
    print("=" * 70)
    print("💡 学习建议")
    print("=" * 70 + "\n")
    
    if not completed:
        first_module = modules[0]
        print(f"🎯 建议从第一个模块开始: {first_module.title}")
        print(f"   这个模块没有前置依赖，适合零基础学习者。")
        print(f"   预计学习时间: {first_module.estimated_hours}小时")
    else:
        next_modules = [m for m in modules if m.id not in completed 
                       and manager.can_access_module(m.id, completed)[0]]
        if next_modules:
            print("🎯 你可以继续学习以下模块:")
            for m in next_modules:
                print(f"   • {m.title} ({m.estimated_hours}小时)")
        else:
            remaining = [m for m in modules if m.id not in completed]
            if remaining:
                print("🔒 还有模块需要完成前置依赖:")
                for m in remaining:
                    _, msg = manager.can_access_module(m.id, completed)
                    print(f"   • {m.title}: {msg}")
            else:
                print("🎉 恭喜！你已经完成了所有模块！")
    
    print("\n" + "=" * 70)
    print("🚀 开始学习")
    print("=" * 70 + "\n")
    
    print("运行以下命令开始交互式学习:")
    print("  python start_learning.py")
    print("\n或者查看详细的学习路线图:")
    print("  cat LEARNING_ROADMAP.md")
    print("\n或者查看快速入门指南:")
    print("  cat QUICKSTART.md")
    
    print("\n" + "=" * 70)
    print("祝你学习愉快！💪")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
