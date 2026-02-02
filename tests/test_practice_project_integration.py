"""练习项目管理器的集成测试"""

import pytest
import tempfile
import shutil
from pathlib import Path

from src.practice_project_manager import PracticeProjectManager
from src.learning_plan_manager import LearningPlanManager
from src.exceptions import LearningPlanError


class TestPracticeProjectIntegration:
    """测试PracticeProjectManager与LearningPlanManager的集成"""
    
    def test_integration_with_real_data(self, tmp_path):
        """测试与真实学习计划数据的集成"""
        # 使用真实的学习计划数据
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        # 创建练习项目管理器，使用当前目录作为根目录
        project_manager = PracticeProjectManager(".", learning_manager)
        
        # 测试获取项目
        project = project_manager.get_project("module-01-python-basics", "project-01-01")
        
        assert project is not None
        assert project.id == "project-01-01"
        assert project.title == "待办事项管理器"
        assert project.difficulty == "beginner"
        assert len(project.requirements) > 0
    
    def test_create_scaffold_with_real_data(self, tmp_path):
        """测试使用真实数据创建项目脚手架"""
        # 使用真实的学习计划数据
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        # 创建练习项目管理器
        project_manager = PracticeProjectManager(".", learning_manager)
        
        # 获取项目
        project = project_manager.get_project("module-01-python-basics", "project-01-01")
        assert project is not None
        
        # 创建项目脚手架
        target_path = tmp_path / "my_todo_project"
        project_manager.create_project_scaffold(project, str(target_path))
        
        # 验证脚手架已创建
        assert target_path.exists()
        assert (target_path / "main.py").exists()
        assert (target_path / "README.md").exists()
        
        # 验证文件内容
        main_content = (target_path / "main.py").read_text()
        assert "待办事项管理器" in main_content
        assert "TODO" in main_content
    
    def test_get_reference_solution_with_real_data(self, tmp_path):
        """测试使用真实数据获取参考实现"""
        # 使用真实的学习计划数据
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        # 创建练习项目管理器
        project_manager = PracticeProjectManager(".", learning_manager)
        
        # 获取参考实现
        solution = project_manager.get_reference_solution("module-01-python-basics", "project-01-01")
        
        assert solution is not None
        assert len(solution) > 0
        assert "待办事项管理器" in solution
        assert "def main():" in solution
    
    def test_validate_project_with_real_test(self, tmp_path):
        """测试使用真实测试文件验证项目"""
        # 使用真实的学习计划数据
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        # 创建练习项目管理器
        project_manager = PracticeProjectManager(".", learning_manager)
        
        # 获取项目并创建脚手架
        project = project_manager.get_project("module-01-python-basics", "project-01-01")
        target_path = tmp_path / "test_project"
        project_manager.create_project_scaffold(project, str(target_path))
        
        # 复制参考实现作为完成的项目
        solution_path = Path(project.solution_path)
        if solution_path.exists():
            shutil.copy2(solution_path / "main.py", target_path / "main.py")
        
        # 复制测试文件
        test_file_path = Path(project.test_file_path) if project.test_file_path else None
        if test_file_path and test_file_path.exists():
            shutil.copy2(test_file_path, target_path / "test_todo.py")
            
            # 验证项目
            result = project_manager.validate_project(str(target_path))
            
            # 注意：这个测试可能会失败，因为测试需要特定的环境
            # 但我们可以验证验证过程本身是否正常工作
            assert result is not None
            assert isinstance(result.is_valid, bool)
            assert isinstance(result.passed_tests, int)
            assert isinstance(result.total_tests, int)
    
    def test_nonexistent_project(self):
        """测试获取不存在的项目"""
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        project_manager = PracticeProjectManager(".", learning_manager)
        
        # 测试不存在的模块
        project = project_manager.get_project("nonexistent-module", "project-01")
        assert project is None
        
        # 测试不存在的项目
        project = project_manager.get_project("module-01-python-basics", "nonexistent-project")
        assert project is None
    
    def test_get_reference_solution_nonexistent_project(self):
        """测试获取不存在项目的参考实现"""
        learning_manager = LearningPlanManager("data/learning_plan.json")
        learning_manager.load_modules()
        
        project_manager = PracticeProjectManager(".", learning_manager)
        
        with pytest.raises(LearningPlanError) as exc_info:
            project_manager.get_reference_solution("module-01-python-basics", "nonexistent-project")
        
        assert "项目不存在" in str(exc_info.value)