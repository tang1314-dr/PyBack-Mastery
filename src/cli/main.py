"""主CLI程序

提供命令行界面来管理Python后端学习计划，包括查看模块、跟踪进度、运行示例等功能。
"""

import argparse
import sys
import os
from pathlib import Path
from typing import Optional

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from learning_plan_manager import LearningPlanManager
from progress_tracker import ProgressTracker
from code_example_manager import CodeExampleManager
from practice_project_manager import PracticeProjectManager
from exceptions import LearningPlanError


class LearningPlanCLI:
    """学习计划命令行界面"""
    
    def __init__(self):
        """初始化CLI"""
        # 设置数据路径
        self.data_dir = Path(__file__).parent.parent.parent / "data"
        self.learning_materials_dir = Path(__file__).parent.parent.parent / "learning_materials"
        self.examples_dir = Path(__file__).parent.parent.parent / "examples"
        
        # 初始化管理器
        self.learning_plan_manager = LearningPlanManager(
            str(self.data_dir / "learning_plan.json")
        )
        self.progress_tracker = ProgressTracker(
            str(self.data_dir / "progress.json")
        )
        self.code_example_manager = CodeExampleManager(
            str(self.learning_materials_dir)
        )
        self.practice_project_manager = PracticeProjectManager(
            str(self.learning_materials_dir),
            self.learning_plan_manager
        )
        
        # 加载数据
        try:
            self.learning_plan_manager.load_modules()
            self.progress_tracker.load_progress()
        except LearningPlanError as e:
            print(f"错误: {e}")
            sys.exit(1)
    
    def list_modules(self) -> None:
        """列出所有学习模块"""
        print("\n=== Python后端学习计划 ===\n")
        
        modules = self.learning_plan_manager.get_all_modules()
        completed_modules = self.progress_tracker.get_completed_modules()
        
        for module in modules:
            # 获取模块进度
            progress = self.progress_tracker.get_module_progress(module.id)
            status_icon = self._get_status_icon(progress.status)
            
            # 检查前置依赖
            can_access, error_msg = self.learning_plan_manager.can_access_module(
                module.id, completed_modules
            )
            access_status = "✓" if can_access else "✗"
            
            print(f"{status_icon} {access_status} {module.order:2d}. {module.title}")
            print(f"    {module.description}")
            print(f"    预计时间: {module.estimated_hours}小时")
            
            if module.prerequisites:
                prereq_titles = []
                for prereq_id in module.prerequisites:
                    prereq_module = self.learning_plan_manager.get_module(prereq_id)
                    if prereq_module:
                        prereq_titles.append(prereq_module.title)
                print(f"    前置要求: {', '.join(prereq_titles)}")
            
            if not can_access and error_msg:
                print(f"    ⚠️  {error_msg}")
            
            print()
        
        # 显示整体进度
        total_modules = len(modules)
        overall_progress = self.progress_tracker.get_overall_progress(total_modules)
        print(f"整体进度: {overall_progress:.1f}% ({len(completed_modules)}/{total_modules})")
    
    def show_module(self, module_id: str) -> None:
        """显示模块详情"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 获取进度信息
        progress = self.progress_tracker.get_module_progress(module.id)
        completed_modules = self.progress_tracker.get_completed_modules()
        can_access, error_msg = self.learning_plan_manager.can_access_module(
            module.id, completed_modules
        )
        
        print(f"\n=== {module.title} ===\n")
        print(f"描述: {module.description}")
        print(f"状态: {self._get_status_text(progress.status)}")
        print(f"预计时间: {module.estimated_hours}小时")
        print(f"可访问: {'是' if can_access else '否'}")
        
        if not can_access and error_msg:
            print(f"访问限制: {error_msg}")
        
        # 显示学习目标
        if module.learning_objectives:
            print(f"\n学习目标:")
            for i, objective in enumerate(module.learning_objectives, 1):
                print(f"  {i}. {objective}")
        
        # 显示知识点
        if module.topics:
            print(f"\n知识点 ({len(module.topics)}个):")
            for topic in sorted(module.topics, key=lambda t: t.order):
                print(f"  • {topic.title}")
        
        # 显示代码示例
        if module.code_examples:
            print(f"\n代码示例 ({len(module.code_examples)}个):")
            for example in module.code_examples:
                print(f"  • {example.title} - {example.description}")
        
        # 显示练习项目
        if module.practice_projects:
            print(f"\n练习项目 ({len(module.practice_projects)}个):")
            for project in module.practice_projects:
                completed_icon = "✓" if project.id in progress.completed_projects else "○"
                print(f"  {completed_icon} {project.title} ({project.difficulty})")
                print(f"    {project.description}")
                print(f"    预计时间: {project.estimated_hours}小时")
        
        # 显示进度信息
        if progress.started_at:
            print(f"\n开始时间: {progress.started_at.strftime('%Y-%m-%d %H:%M')}")
        if progress.completed_at:
            print(f"完成时间: {progress.completed_at.strftime('%Y-%m-%d %H:%M')}")
    
    def show_progress(self) -> None:
        """显示学习进度"""
        print("\n=== 学习进度 ===\n")
        
        modules = self.learning_plan_manager.get_all_modules()
        total_modules = len(modules)
        completed_modules = self.progress_tracker.get_completed_modules()
        overall_progress = self.progress_tracker.get_overall_progress(total_modules)
        
        print(f"整体进度: {overall_progress:.1f}%")
        print(f"已完成模块: {len(completed_modules)}/{total_modules}")
        
        # 显示各模块进度
        print(f"\n模块进度详情:")
        for module in modules:
            progress = self.progress_tracker.get_module_progress(module.id)
            status_icon = self._get_status_icon(progress.status)
            status_text = self._get_status_text(progress.status)
            
            print(f"{status_icon} {module.title} - {status_text}")
            
            if progress.completed_projects:
                print(f"    已完成项目: {len(progress.completed_projects)}个")
            
            if progress.started_at and progress.status != "not_started":
                print(f"    开始时间: {progress.started_at.strftime('%Y-%m-%d %H:%M')}")
            
            if progress.completed_at:
                print(f"    完成时间: {progress.completed_at.strftime('%Y-%m-%d %H:%M')}")
    
    def start_module(self, module_id: str) -> None:
        """开始学习某个模块"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 检查是否可以访问
        completed_modules = self.progress_tracker.get_completed_modules()
        can_access, error_msg = self.learning_plan_manager.can_access_module(
            module.id, completed_modules
        )
        
        if not can_access:
            print(f"错误: 无法开始学习此模块")
            print(f"原因: {error_msg}")
            return
        
        # 检查当前状态
        progress = self.progress_tracker.get_module_progress(module.id)
        if progress.status == "completed":
            print(f"模块 '{module.title}' 已经完成")
            return
        
        if progress.status == "in_progress":
            print(f"模块 '{module.title}' 已经在学习中")
        else:
            # 标记为进行中（这会自动设置开始时间）
            self.progress_tracker.mark_project_complete(module.id, "started")
            self.progress_tracker.save_progress()
            print(f"开始学习模块: {module.title}")
        
        # 显示学习建议
        print(f"\n学习建议:")
        print(f"1. 阅读模块描述和学习目标")
        print(f"2. 查看代码示例: python -m src.cli.main examples {module.id}")
        print(f"3. 完成练习项目: python -m src.cli.main projects {module.id}")
        print(f"4. 完成后标记模块: python -m src.cli.main complete {module.id}")
    
    def complete_module(self, module_id: str) -> None:
        """标记模块完成"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 检查当前状态
        progress = self.progress_tracker.get_module_progress(module.id)
        if progress.status == "completed":
            print(f"模块 '{module.title}' 已经完成")
            return
        
        # 标记完成
        self.progress_tracker.mark_module_complete(module.id)
        self.progress_tracker.save_progress()
        
        print(f"✓ 模块 '{module.title}' 已标记为完成!")
        
        # 显示下一个模块建议
        next_module = self.learning_plan_manager.get_next_module(module.id)
        if next_module:
            completed_modules = self.progress_tracker.get_completed_modules()
            can_access, _ = self.learning_plan_manager.can_access_module(
                next_module.id, completed_modules
            )
            if can_access:
                print(f"\n建议下一个学习模块: {next_module.title}")
                print(f"开始学习: python -m src.cli.main start {next_module.id}")
        
        # 显示整体进度
        modules = self.learning_plan_manager.get_all_modules()
        overall_progress = self.progress_tracker.get_overall_progress(len(modules))
        print(f"\n当前整体进度: {overall_progress:.1f}%")
    
    def list_examples(self, module_id: str) -> None:
        """列出模块的代码示例"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        print(f"\n=== {module.title} - 代码示例 ===\n")
        
        if not module.code_examples:
            print("此模块没有代码示例")
            return
        
        for i, example in enumerate(module.code_examples, 1):
            print(f"{i}. {example.title}")
            print(f"   描述: {example.description}")
            print(f"   文件: {example.file_path}")
            print(f"   语言: {example.language}")
            
            if example.dependencies:
                print(f"   依赖: {', '.join(example.dependencies)}")
            
            if example.tags:
                print(f"   标签: {', '.join(example.tags)}")
            
            print(f"   运行: python -m src.cli.main run {module_id} {example.id}")
            print()
    
    def run_example(self, module_id: str, example_id: str) -> None:
        """运行代码示例"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 查找示例
        example = None
        for ex in module.code_examples:
            if ex.id == example_id:
                example = ex
                break
        
        if not example:
            print(f"错误: 示例 '{example_id}' 不存在")
            print(f"可用示例: {', '.join([ex.id for ex in module.code_examples])}")
            return
        
        print(f"\n=== 运行代码示例: {example.title} ===\n")
        print(f"描述: {example.description}")
        print(f"文件: {example.file_path}")
        
        # 检查依赖
        if example.dependencies:
            print(f"依赖: {', '.join(example.dependencies)}")
            print("请确保已安装所有依赖包")
        
        print(f"\n{'='*50}")
        print("执行结果:")
        print(f"{'='*50}")
        
        try:
            # 运行示例
            result = self.code_example_manager.run_example(example)
            
            if result.success:
                print(result.output)
                print(f"\n✓ 执行成功 (耗时: {result.execution_time:.2f}秒)")
            else:
                print("❌ 执行失败")
                if result.output:
                    print(f"输出: {result.output}")
                if result.error:
                    print(f"错误: {result.error}")
                print(f"耗时: {result.execution_time:.2f}秒")
        
        except LearningPlanError as e:
            print(f"❌ 运行失败: {e}")
        except Exception as e:
            print(f"❌ 发生未预期的错误: {e}")
    
    def run_all_examples(self, module_id: str) -> None:
        """运行模块的所有代码示例"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        if not module.code_examples:
            print(f"模块 '{module.title}' 没有代码示例")
            return
        
        print(f"\n=== 运行所有代码示例: {module.title} ===\n")
        
        success_count = 0
        total_count = len(module.code_examples)
        
        for i, example in enumerate(module.code_examples, 1):
            print(f"[{i}/{total_count}] 运行: {example.title}")
            
            try:
                result = self.code_example_manager.run_example(example)
                
                if result.success:
                    print(f"  ✓ 成功 ({result.execution_time:.2f}s)")
                    success_count += 1
                else:
                    print(f"  ❌ 失败 ({result.execution_time:.2f}s)")
                    if result.error:
                        print(f"     错误: {result.error}")
            
            except Exception as e:
                print(f"  ❌ 异常: {e}")
        
        print(f"\n执行完成: {success_count}/{total_count} 个示例成功")
        
        if success_count == total_count:
            print("🎉 所有示例都运行成功!")
        elif success_count > 0:
            print("⚠️  部分示例运行失败，请检查错误信息")
        else:
            print("❌ 所有示例都运行失败，请检查环境配置")
    
    def list_projects(self, module_id: str) -> None:
        """列出模块的练习项目"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        print(f"\n=== {module.title} - 练习项目 ===\n")
        
        if not module.practice_projects:
            print("此模块没有练习项目")
            return
        
        # 获取进度信息
        progress = self.progress_tracker.get_module_progress(module.id)
        
        for i, project in enumerate(module.practice_projects, 1):
            completed_icon = "✓" if project.id in progress.completed_projects else "○"
            
            print(f"{completed_icon} {i}. {project.title} ({project.difficulty})")
            print(f"   描述: {project.description}")
            print(f"   预计时间: {project.estimated_hours}小时")
            
            if project.requirements:
                print(f"   要求:")
                for req in project.requirements:
                    print(f"     • {req}")
            
            if project.tags:
                print(f"   标签: {', '.join(project.tags)}")
            
            print(f"   创建项目: python -m src.cli.main create {module_id} {project.id} <目标路径>")
            print(f"   查看参考: python -m src.cli.main solution {module_id} {project.id}")
            print()
    
    def create_project(self, module_id: str, project_id: str, target_path: str) -> None:
        """创建练习项目脚手架"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 查找项目
        project = None
        for proj in module.practice_projects:
            if proj.id == project_id:
                project = proj
                break
        
        if not project:
            print(f"错误: 项目 '{project_id}' 不存在")
            print(f"可用项目: {', '.join([p.id for p in module.practice_projects])}")
            return
        
        print(f"\n=== 创建练习项目: {project.title} ===\n")
        print(f"描述: {project.description}")
        print(f"难度: {project.difficulty}")
        print(f"目标路径: {target_path}")
        
        try:
            # 创建项目脚手架
            self.practice_project_manager.create_project_scaffold(project, target_path)
            print(f"\n✓ 项目脚手架创建成功!")
            print(f"项目路径: {target_path}")
            
            # 显示项目要求
            if project.requirements:
                print(f"\n项目要求:")
                for i, req in enumerate(project.requirements, 1):
                    print(f"  {i}. {req}")
            
            # 显示下一步建议
            print(f"\n下一步:")
            print(f"1. 进入项目目录: cd {target_path}")
            print(f"2. 阅读项目文件和注释")
            print(f"3. 根据要求完成代码实现")
            print(f"4. 查看参考实现: python -m src.cli.main solution {module_id} {project_id}")
        
        except LearningPlanError as e:
            print(f"❌ 创建失败: {e}")
        except Exception as e:
            print(f"❌ 发生未预期的错误: {e}")
    
    def show_solution(self, module_id: str, project_id: str) -> None:
        """查看练习项目的参考实现"""
        module = self.learning_plan_manager.get_module(module_id)
        if not module:
            print(f"错误: 模块 '{module_id}' 不存在")
            return
        
        # 查找项目
        project = None
        for proj in module.practice_projects:
            if proj.id == project_id:
                project = proj
                break
        
        if not project:
            print(f"错误: 项目 '{project_id}' 不存在")
            print(f"可用项目: {', '.join([p.id for p in module.practice_projects])}")
            return
        
        print(f"\n=== 参考实现: {project.title} ===\n")
        
        try:
            # 获取参考实现
            solution_content = self.practice_project_manager.get_reference_solution(
                module_id, project_id
            )
            
            print(solution_content)
            
            # 标记项目完成（查看参考实现表示学习了该项目）
            progress = self.progress_tracker.get_module_progress(module.id)
            if project.id not in progress.completed_projects:
                self.progress_tracker.mark_project_complete(module.id, project.id)
                self.progress_tracker.save_progress()
                print(f"\n✓ 项目 '{project.title}' 已标记为已学习")
        
        except LearningPlanError as e:
            print(f"❌ 获取参考实现失败: {e}")
        except Exception as e:
            print(f"❌ 发生未预期的错误: {e}")
    
    def validate_project(self, project_path: str) -> None:
        """验证练习项目"""
        if not os.path.exists(project_path):
            print(f"错误: 项目路径不存在: {project_path}")
            return
        
        print(f"\n=== 验证项目: {project_path} ===\n")
        
        try:
            # 验证项目
            result = self.practice_project_manager.validate_project(project_path)
            
            print(f"验证结果: {'✓ 通过' if result.is_valid else '❌ 未通过'}")
            print(f"测试统计: {result.passed_tests}/{result.total_tests} 通过")
            
            if result.errors:
                print(f"\n错误信息:")
                for error in result.errors:
                    print(f"  • {error}")
            
            if result.suggestions:
                print(f"\n建议:")
                for suggestion in result.suggestions:
                    print(f"  • {suggestion}")
            
            if result.is_valid:
                print(f"\n🎉 恭喜! 项目验证通过!")
            else:
                print(f"\n💪 继续努力! 根据上面的建议修改代码后重新验证")
        
        except LearningPlanError as e:
            print(f"❌ 验证失败: {e}")
        except Exception as e:
            print(f"❌ 发生未预期的错误: {e}")
    
    def _get_status_icon(self, status: str) -> str:
        """获取状态图标"""
        icons = {
            "not_started": "○",
            "in_progress": "◐",
            "completed": "●"
        }
        return icons.get(status, "?")
    
    def _get_status_text(self, status: str) -> str:
        """获取状态文本"""
        texts = {
            "not_started": "未开始",
            "in_progress": "学习中",
            "completed": "已完成"
        }
        return texts.get(status, "未知")


def create_parser() -> argparse.ArgumentParser:
    """创建命令行参数解析器"""
    parser = argparse.ArgumentParser(
        description="Python后端学习计划管理工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法:
  python -m src.cli.main list                    # 列出所有模块
  python -m src.cli.main show module-01          # 显示模块详情
  python -m src.cli.main progress                # 显示学习进度
  python -m src.cli.main start module-01         # 开始学习模块
  python -m src.cli.main complete module-01      # 标记模块完成
  python -m src.cli.main examples module-01      # 列出模块的代码示例
  python -m src.cli.main run module-01           # 运行模块的所有代码示例
  python -m src.cli.main run module-01 example-01-01  # 运行指定的代码示例
  python -m src.cli.main projects module-01      # 列出模块的练习项目
  python -m src.cli.main create module-01 project-01-01 ./my_project  # 创建项目脚手架
  python -m src.cli.main solution module-01 project-01-01  # 查看参考实现
  python -m src.cli.main validate ./my_project   # 验证项目
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="可用命令")
    
    # list命令
    subparsers.add_parser("list", help="列出所有学习模块")
    
    # show命令
    show_parser = subparsers.add_parser("show", help="显示模块详情")
    show_parser.add_argument("module_id", help="模块ID")
    
    # progress命令
    subparsers.add_parser("progress", help="显示学习进度")
    
    # start命令
    start_parser = subparsers.add_parser("start", help="开始学习某个模块")
    start_parser.add_argument("module_id", help="模块ID")
    
    # complete命令
    complete_parser = subparsers.add_parser("complete", help="标记模块完成")
    complete_parser.add_argument("module_id", help="模块ID")
    
    # examples命令
    examples_parser = subparsers.add_parser("examples", help="列出模块的代码示例")
    examples_parser.add_argument("module_id", help="模块ID")
    
    # run命令
    run_parser = subparsers.add_parser("run", help="运行代码示例")
    run_parser.add_argument("module_id", help="模块ID")
    run_parser.add_argument("example_id", nargs="?", help="示例ID (可选，不提供则运行所有示例)")
    
    # projects命令
    projects_parser = subparsers.add_parser("projects", help="列出模块的练习项目")
    projects_parser.add_argument("module_id", help="模块ID")
    
    # create命令
    create_parser = subparsers.add_parser("create", help="创建练习项目脚手架")
    create_parser.add_argument("module_id", help="模块ID")
    create_parser.add_argument("project_id", help="项目ID")
    create_parser.add_argument("target_path", help="目标路径")
    
    # solution命令
    solution_parser = subparsers.add_parser("solution", help="查看练习项目的参考实现")
    solution_parser.add_argument("module_id", help="模块ID")
    solution_parser.add_argument("project_id", help="项目ID")
    
    # validate命令
    validate_parser = subparsers.add_parser("validate", help="验证练习项目")
    validate_parser.add_argument("project_path", help="项目路径")
    
    return parser


def main():
    """主函数"""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    try:
        cli = LearningPlanCLI()
        
        if args.command == "list":
            cli.list_modules()
        elif args.command == "show":
            cli.show_module(args.module_id)
        elif args.command == "progress":
            cli.show_progress()
        elif args.command == "start":
            cli.start_module(args.module_id)
        elif args.command == "complete":
            cli.complete_module(args.module_id)
        elif args.command == "examples":
            cli.list_examples(args.module_id)
        elif args.command == "run":
            if args.example_id:
                cli.run_example(args.module_id, args.example_id)
            else:
                cli.run_all_examples(args.module_id)
        elif args.command == "projects":
            cli.list_projects(args.module_id)
        elif args.command == "create":
            cli.create_project(args.module_id, args.project_id, args.target_path)
        elif args.command == "solution":
            cli.show_solution(args.module_id, args.project_id)
        elif args.command == "validate":
            cli.validate_project(args.project_path)
        else:
            parser.print_help()
    
    except KeyboardInterrupt:
        print("\n操作已取消")
    except Exception as e:
        print(f"发生错误: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()