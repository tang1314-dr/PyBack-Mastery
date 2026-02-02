"""CLI集成测试

测试CLI命令行界面的完整功能，包括命令行参数解析、用户交互流程和完整的学习流程。
"""

import pytest
import tempfile
import json
import os
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
from io import StringIO

# 添加src目录到Python路径
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cli.main import LearningPlanCLI, create_parser, main


class TestCLIIntegration:
    """CLI集成测试类"""
    
    @pytest.fixture
    def temp_data_dir(self):
        """创建临时数据目录"""
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # 创建测试用的学习计划数据
            learning_plan_data = {
                "modules": [
                    {
                        "id": "test-module-01",
                        "title": "测试模块1",
                        "description": "第一个测试模块",
                        "order": 1,
                        "prerequisites": [],
                        "learning_objectives": ["目标1", "目标2"],
                        "estimated_hours": 2,
                        "topics": [
                            {
                                "id": "topic-01",
                                "title": "测试知识点",
                                "content": "知识点内容",
                                "order": 1
                            }
                        ],
                        "code_examples": [
                            {
                                "id": "example-01",
                                "title": "测试示例",
                                "description": "示例描述",
                                "file_path": "test_example.py",
                                "language": "python",
                                "dependencies": [],
                                "tags": ["测试"]
                            }
                        ],
                        "practice_projects": [
                            {
                                "id": "project-01",
                                "title": "测试项目",
                                "description": "项目描述",
                                "difficulty": "beginner",
                                "requirements": ["要求1", "要求2"],
                                "scaffold_path": "test_scaffold",
                                "solution_path": "test_solution",
                                "test_file_path": None,
                                "estimated_hours": 1,
                                "tags": ["测试"]
                            }
                        ]
                    },
                    {
                        "id": "test-module-02",
                        "title": "测试模块2",
                        "description": "第二个测试模块",
                        "order": 2,
                        "prerequisites": ["test-module-01"],
                        "learning_objectives": ["目标3", "目标4"],
                        "estimated_hours": 3,
                        "topics": [],
                        "code_examples": [],
                        "practice_projects": []
                    }
                ]
            }
            
            # 写入学习计划数据文件
            with open(temp_path / "learning_plan.json", "w", encoding="utf-8") as f:
                json.dump(learning_plan_data, f, indent=2, ensure_ascii=False)
            
            yield temp_path
    
    @pytest.fixture
    def cli_with_temp_data(self, temp_data_dir):
        """创建使用临时数据的CLI实例"""
        with patch.object(LearningPlanCLI, '__init__') as mock_init:
            # 创建CLI实例但不调用原始的__init__
            cli = LearningPlanCLI.__new__(LearningPlanCLI)
            
            # 手动设置属性
            cli.data_dir = temp_data_dir
            cli.learning_materials_dir = temp_data_dir
            cli.examples_dir = temp_data_dir
            
            # 导入管理器类
            from learning_plan_manager import LearningPlanManager
            from progress_tracker import ProgressTracker
            from code_example_manager import CodeExampleManager
            from practice_project_manager import PracticeProjectManager
            
            # 初始化管理器
            cli.learning_plan_manager = LearningPlanManager(
                str(temp_data_dir / "learning_plan.json")
            )
            cli.progress_tracker = ProgressTracker(
                str(temp_data_dir / "progress.json")
            )
            cli.code_example_manager = CodeExampleManager(str(temp_data_dir))
            cli.practice_project_manager = PracticeProjectManager(
                str(temp_data_dir), cli.learning_plan_manager
            )
            
            # 加载数据
            cli.learning_plan_manager.load_modules()
            cli.progress_tracker.load_progress()
            
            return cli
    
    def test_command_line_parser(self):
        """测试命令行参数解析"""
        parser = create_parser()
        
        # 测试list命令
        args = parser.parse_args(["list"])
        assert args.command == "list"
        
        # 测试show命令
        args = parser.parse_args(["show", "module-01"])
        assert args.command == "show"
        assert args.module_id == "module-01"
        
        # 测试progress命令
        args = parser.parse_args(["progress"])
        assert args.command == "progress"
        
        # 测试start命令
        args = parser.parse_args(["start", "module-01"])
        assert args.command == "start"
        assert args.module_id == "module-01"
        
        # 测试complete命令
        args = parser.parse_args(["complete", "module-01"])
        assert args.command == "complete"
        assert args.module_id == "module-01"
        
        # 测试examples命令
        args = parser.parse_args(["examples", "module-01"])
        assert args.command == "examples"
        assert args.module_id == "module-01"
        
        # 测试run命令（带示例ID）
        args = parser.parse_args(["run", "module-01", "example-01"])
        assert args.command == "run"
        assert args.module_id == "module-01"
        assert args.example_id == "example-01"
        
        # 测试run命令（不带示例ID）
        args = parser.parse_args(["run", "module-01"])
        assert args.command == "run"
        assert args.module_id == "module-01"
        assert args.example_id is None
        
        # 测试projects命令
        args = parser.parse_args(["projects", "module-01"])
        assert args.command == "projects"
        assert args.module_id == "module-01"
        
        # 测试create命令
        args = parser.parse_args(["create", "module-01", "project-01", "/path/to/project"])
        assert args.command == "create"
        assert args.module_id == "module-01"
        assert args.project_id == "project-01"
        assert args.target_path == "/path/to/project"
        
        # 测试solution命令
        args = parser.parse_args(["solution", "module-01", "project-01"])
        assert args.command == "solution"
        assert args.module_id == "module-01"
        assert args.project_id == "project-01"
        
        # 测试validate命令
        args = parser.parse_args(["validate", "/path/to/project"])
        assert args.command == "validate"
        assert args.project_path == "/path/to/project"
    
    def test_list_modules_command(self, cli_with_temp_data, capsys):
        """测试list命令"""
        cli = cli_with_temp_data
        cli.list_modules()
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含模块信息
        assert "Python后端学习计划" in output
        assert "测试模块1" in output
        assert "测试模块2" in output
        assert "整体进度" in output
    
    def test_show_module_command(self, cli_with_temp_data, capsys):
        """测试show命令"""
        cli = cli_with_temp_data
        cli.show_module("test-module-01")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含模块详情
        assert "测试模块1" in output
        assert "第一个测试模块" in output
        assert "学习目标" in output
        assert "知识点" in output
        assert "代码示例" in output
        assert "练习项目" in output
    
    def test_show_nonexistent_module(self, cli_with_temp_data, capsys):
        """测试显示不存在的模块"""
        cli = cli_with_temp_data
        cli.show_module("nonexistent-module")
        
        captured = capsys.readouterr()
        output = captured.out
        
        assert "错误" in output
        assert "不存在" in output
    
    def test_progress_command(self, cli_with_temp_data, capsys):
        """测试progress命令"""
        cli = cli_with_temp_data
        cli.show_progress()
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含进度信息
        assert "学习进度" in output
        assert "整体进度" in output
        assert "已完成模块" in output
        assert "模块进度详情" in output
    
    def test_start_module_command(self, cli_with_temp_data, capsys):
        """测试start命令"""
        cli = cli_with_temp_data
        cli.start_module("test-module-01")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含开始学习的信息
        assert "开始学习模块" in output or "已经在学习中" in output
        assert "学习建议" in output
    
    def test_start_module_with_prerequisites(self, cli_with_temp_data, capsys):
        """测试开始有前置依赖的模块"""
        cli = cli_with_temp_data
        cli.start_module("test-module-02")  # 依赖test-module-01
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含前置依赖错误信息
        assert "错误" in output
        assert "无法开始学习" in output or "需要先完成" in output
    
    def test_complete_module_command(self, cli_with_temp_data, capsys):
        """测试complete命令"""
        cli = cli_with_temp_data
        cli.complete_module("test-module-01")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含完成信息
        assert "已标记为完成" in output
        assert "当前整体进度" in output
    
    def test_examples_command(self, cli_with_temp_data, capsys):
        """测试examples命令"""
        cli = cli_with_temp_data
        cli.list_examples("test-module-01")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含示例信息
        assert "代码示例" in output
        assert "测试示例" in output
        assert "示例描述" in output
    
    def test_projects_command(self, cli_with_temp_data, capsys):
        """测试projects命令"""
        cli = cli_with_temp_data
        cli.list_projects("test-module-01")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证输出包含项目信息
        assert "练习项目" in output
        assert "测试项目" in output
        assert "项目描述" in output
        assert "beginner" in output
    
    def test_complete_learning_flow(self, cli_with_temp_data, capsys):
        """测试完整的学习流程"""
        cli = cli_with_temp_data
        
        # 1. 查看所有模块
        cli.list_modules()
        
        # 2. 查看第一个模块详情
        cli.show_module("test-module-01")
        
        # 3. 开始学习第一个模块
        cli.start_module("test-module-01")
        
        # 4. 查看代码示例
        cli.list_examples("test-module-01")
        
        # 5. 查看练习项目
        cli.list_projects("test-module-01")
        
        # 6. 完成第一个模块
        cli.complete_module("test-module-01")
        
        # 7. 查看进度
        cli.show_progress()
        
        # 8. 尝试开始第二个模块（现在应该可以了）
        cli.start_module("test-module-02")
        
        captured = capsys.readouterr()
        output = captured.out
        
        # 验证整个流程都有输出
        assert len(output) > 0
        assert "Python后端学习计划" in output
        assert "已标记为完成" in output
    
    @patch('sys.argv', ['main.py', 'list'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_list_command(self, mock_cli_class):
        """测试main函数处理list命令"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        
        main()
        
        mock_cli_class.assert_called_once()
        mock_cli.list_modules.assert_called_once()
    
    @patch('sys.argv', ['main.py', 'show', 'module-01'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_show_command(self, mock_cli_class):
        """测试main函数处理show命令"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        
        main()
        
        mock_cli_class.assert_called_once()
        mock_cli.show_module.assert_called_once_with('module-01')
    
    @patch('sys.argv', ['main.py', 'run', 'module-01', 'example-01'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_run_command_with_example(self, mock_cli_class):
        """测试main函数处理run命令（带示例ID）"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        
        main()
        
        mock_cli_class.assert_called_once()
        mock_cli.run_example.assert_called_once_with('module-01', 'example-01')
    
    @patch('sys.argv', ['main.py', 'run', 'module-01'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_run_command_all_examples(self, mock_cli_class):
        """测试main函数处理run命令（运行所有示例）"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        
        main()
        
        mock_cli_class.assert_called_once()
        mock_cli.run_all_examples.assert_called_once_with('module-01')
    
    @patch('sys.argv', ['main.py'])
    def test_main_function_no_command(self, capsys):
        """测试main函数没有命令参数时显示帮助"""
        with patch('src.cli.main.LearningPlanCLI'):
            main()
        
        # 应该显示帮助信息（通过parser.print_help()）
        # 这里我们主要测试不会崩溃
    
    @patch('sys.argv', ['main.py', 'list'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_keyboard_interrupt(self, mock_cli_class, capsys):
        """测试main函数处理键盘中断"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        mock_cli.list_modules.side_effect = KeyboardInterrupt()
        
        main()
        
        captured = capsys.readouterr()
        assert "操作已取消" in captured.out
    
    @patch('sys.argv', ['main.py', 'list'])
    @patch('src.cli.main.LearningPlanCLI')
    def test_main_function_exception_handling(self, mock_cli_class, capsys):
        """测试main函数处理异常"""
        mock_cli = MagicMock()
        mock_cli_class.return_value = mock_cli
        mock_cli.list_modules.side_effect = Exception("测试异常")
        
        with pytest.raises(SystemExit):
            main()
        
        captured = capsys.readouterr()
        assert "发生错误" in captured.out
        assert "测试异常" in captured.out
    
    def test_user_interaction_flow(self, cli_with_temp_data):
        """测试用户交互流程"""
        cli = cli_with_temp_data
        
        # 模拟用户交互流程：查看模块 -> 开始学习 -> 完成模块
        
        # 1. 用户查看可用模块
        modules = cli.learning_plan_manager.get_all_modules()
        assert len(modules) == 2
        assert modules[0].id == "test-module-01"
        
        # 2. 用户检查是否可以开始学习第一个模块
        completed = cli.progress_tracker.get_completed_modules()
        can_access, _ = cli.learning_plan_manager.can_access_module(
            "test-module-01", completed
        )
        assert can_access is True
        
        # 3. 用户开始学习第一个模块
        progress_before = cli.progress_tracker.get_module_progress("test-module-01")
        assert progress_before.status == "not_started"
        
        # 模拟开始学习（通过标记项目开始）
        cli.progress_tracker.mark_project_complete("test-module-01", "started")
        
        progress_after = cli.progress_tracker.get_module_progress("test-module-01")
        assert progress_after.status == "in_progress"
        
        # 4. 用户完成模块
        cli.progress_tracker.mark_module_complete("test-module-01")
        
        progress_final = cli.progress_tracker.get_module_progress("test-module-01")
        assert progress_final.status == "completed"
        
        # 5. 用户检查是否可以开始第二个模块
        completed_after = cli.progress_tracker.get_completed_modules()
        can_access_second, _ = cli.learning_plan_manager.can_access_module(
            "test-module-02", completed_after
        )
        assert can_access_second is True
        
        # 6. 检查整体进度
        overall_progress = cli.progress_tracker.get_overall_progress(2)
        assert overall_progress == 50.0  # 1/2 * 100


if __name__ == "__main__":
    pytest.main([__file__])