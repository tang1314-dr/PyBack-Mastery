"""练习项目管理器的单元测试"""

import pytest
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock
import subprocess

from src.practice_project_manager import PracticeProjectManager
from src.models import PracticeProject, ValidationResult
from src.exceptions import LearningPlanError


class TestPracticeProjectManagerInit:
    """测试PracticeProjectManager初始化"""
    
    def test_init_with_valid_path(self, tmp_path):
        """测试使用有效路径初始化"""
        projects_path = str(tmp_path)
        manager = PracticeProjectManager(projects_path)
        
        assert manager.projects_path == projects_path
        assert manager.projects_root == Path(projects_path)
    
    def test_init_with_nonexistent_path(self, tmp_path):
        """测试使用不存在的路径初始化（应该只记录警告）"""
        nonexistent_path = str(tmp_path / "nonexistent")
        manager = PracticeProjectManager(nonexistent_path)
        
        assert manager.projects_path == nonexistent_path
        assert manager.projects_root == Path(nonexistent_path)


class TestGetProject:
    """测试get_project方法"""
    
    def test_get_project_returns_none_without_manager(self, tmp_path):
        """测试没有LearningPlanManager时get_project返回None"""
        manager = PracticeProjectManager(str(tmp_path))
        
        result = manager.get_project("module-01", "project-01")
        
        assert result is None
    
    def test_get_project_with_learning_plan_manager(self, tmp_path):
        """测试与LearningPlanManager集成时get_project正常工作"""
        from src.learning_plan_manager import LearningPlanManager
        from src.models import LearningModule, PracticeProject
        
        # 创建模拟的学习计划管理器
        learning_manager = Mock()
        
        # 创建测试项目
        test_project = PracticeProject(
            id="project-01",
            title="测试项目",
            description="测试项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/project-01",
            solution_path="solutions/project-01"
        )
        
        # 创建测试模块
        test_module = Mock()
        test_module.practice_projects = [test_project]
        test_module.title = "测试模块"
        
        # 配置模拟对象
        learning_manager.get_module.return_value = test_module
        
        # 创建练习项目管理器
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        # 测试获取项目
        result = manager.get_project("module-01", "project-01")
        
        assert result is not None
        assert result.id == "project-01"
        assert result.title == "测试项目"
        learning_manager.get_module.assert_called_once_with("module-01")
    
    def test_get_project_module_not_found(self, tmp_path):
        """测试模块不存在时get_project返回None"""
        learning_manager = Mock()
        learning_manager.get_module.return_value = None
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        result = manager.get_project("nonexistent-module", "project-01")
        
        assert result is None
        learning_manager.get_module.assert_called_once_with("nonexistent-module")
    
    def test_get_project_project_not_found(self, tmp_path):
        """测试项目不存在时get_project返回None"""
        learning_manager = Mock()
        
        # 创建没有项目的模块
        test_module = Mock()
        test_module.practice_projects = []
        test_module.title = "测试模块"
        
        learning_manager.get_module.return_value = test_module
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        result = manager.get_project("module-01", "nonexistent-project")
        
        assert result is None


class TestCreateProjectScaffold:
    """测试create_project_scaffold方法"""
    
    def test_create_scaffold_from_directory(self, tmp_path):
        """测试从目录创建项目脚手架"""
        # 创建脚手架源目录
        scaffold_dir = tmp_path / "scaffolds" / "project-01"
        scaffold_dir.mkdir(parents=True)
        (scaffold_dir / "main.py").write_text("# TODO: Implement")
        (scaffold_dir / "README.md").write_text("# Project")
        
        # 创建项目对象
        project = PracticeProject(
            id="project-01",
            title="测试项目",
            description="测试项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/project-01",
            solution_path="solutions/project-01"
        )
        
        # 创建管理器
        manager = PracticeProjectManager(str(tmp_path))
        
        # 创建脚手架
        target_path = tmp_path / "user_projects" / "project-01"
        manager.create_project_scaffold(project, str(target_path))
        
        # 验证文件已复制
        assert target_path.exists()
        assert (target_path / "main.py").exists()
        assert (target_path / "README.md").exists()
        assert (target_path / "main.py").read_text() == "# TODO: Implement"
    
    def test_create_scaffold_from_file(self, tmp_path):
        """测试从单个文件创建项目脚手架"""
        # 创建脚手架源文件
        scaffold_file = tmp_path / "scaffolds" / "simple.py"
        scaffold_file.parent.mkdir(parents=True)
        scaffold_file.write_text("# Simple scaffold")
        
        # 创建项目对象
        project = PracticeProject(
            id="project-02",
            title="简单项目",
            description="简单项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/simple.py",
            solution_path="solutions/simple.py"
        )
        
        # 创建管理器
        manager = PracticeProjectManager(str(tmp_path))
        
        # 创建脚手架
        target_path = tmp_path / "user_projects" / "simple"
        manager.create_project_scaffold(project, str(target_path))
        
        # 验证文件已复制
        assert target_path.exists()
        assert (target_path / "simple.py").exists()
        assert (target_path / "simple.py").read_text() == "# Simple scaffold"
    
    def test_create_scaffold_nonexistent_source(self, tmp_path):
        """测试脚手架源不存在时抛出异常"""
        project = PracticeProject(
            id="project-03",
            title="不存在的项目",
            description="测试",
            difficulty="beginner",
            requirements=[],
            scaffold_path="nonexistent/path",
            solution_path="solutions/path"
        )
        
        manager = PracticeProjectManager(str(tmp_path))
        target_path = tmp_path / "target"
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.create_project_scaffold(project, str(target_path))
        
        assert "项目脚手架不存在" in str(exc_info.value)
    
    def test_create_scaffold_target_exists(self, tmp_path):
        """测试目标路径已存在时抛出异常"""
        # 创建脚手架源
        scaffold_dir = tmp_path / "scaffolds" / "project"
        scaffold_dir.mkdir(parents=True)
        (scaffold_dir / "main.py").write_text("# Code")
        
        # 创建已存在的目标路径
        target_path = tmp_path / "existing"
        target_path.mkdir()
        
        project = PracticeProject(
            id="project-04",
            title="测试项目",
            description="测试",
            difficulty="beginner",
            requirements=[],
            scaffold_path="scaffolds/project",
            solution_path="solutions/project"
        )
        
        manager = PracticeProjectManager(str(tmp_path))
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.create_project_scaffold(project, str(target_path))
        
        assert "目标路径已存在" in str(exc_info.value)
    
    def test_create_scaffold_permission_error(self, tmp_path):
        """测试权限错误时抛出异常"""
        # 创建脚手架源
        scaffold_dir = tmp_path / "scaffolds" / "project"
        scaffold_dir.mkdir(parents=True)
        (scaffold_dir / "main.py").write_text("# Code")
        
        project = PracticeProject(
            id="project-05",
            title="测试项目",
            description="测试",
            difficulty="beginner",
            requirements=[],
            scaffold_path="scaffolds/project",
            solution_path="solutions/project"
        )
        
        manager = PracticeProjectManager(str(tmp_path))
        target_path = tmp_path / "target"
        
        # 模拟权限错误
        with patch('shutil.copytree', side_effect=PermissionError("No permission")):
            with pytest.raises(LearningPlanError) as exc_info:
                manager.create_project_scaffold(project, str(target_path))
            
            assert "没有权限创建项目脚手架" in str(exc_info.value)


class TestGetReferenceSolution:
    """测试get_reference_solution方法"""
    
    def test_get_reference_solution_raises_error_without_manager(self, tmp_path):
        """测试没有LearningPlanManager时get_reference_solution抛出异常"""
        manager = PracticeProjectManager(str(tmp_path))
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.get_reference_solution("module-01", "project-01")
        
        assert "需要LearningPlanManager实例" in str(exc_info.value)
    
    def test_get_reference_solution_project_not_found(self, tmp_path):
        """测试项目不存在时get_reference_solution抛出异常"""
        learning_manager = Mock()
        learning_manager.get_module.return_value = None
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.get_reference_solution("module-01", "project-01")
        
        assert "项目不存在" in str(exc_info.value)
    
    def test_get_reference_solution_file_not_found(self, tmp_path):
        """测试参考实现文件不存在时抛出异常"""
        learning_manager = Mock()
        
        # 创建测试项目
        test_project = PracticeProject(
            id="project-01",
            title="测试项目",
            description="测试项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/project-01",
            solution_path="solutions/nonexistent.py"
        )
        
        # 创建测试模块
        test_module = Mock()
        test_module.practice_projects = [test_project]
        test_module.title = "测试模块"
        
        learning_manager.get_module.return_value = test_module
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.get_reference_solution("module-01", "project-01")
        
        assert "参考实现不存在" in str(exc_info.value)
    
    def test_get_reference_solution_single_file(self, tmp_path):
        """测试获取单个文件的参考实现"""
        # 创建参考实现文件
        solution_file = tmp_path / "solutions" / "project-01.py"
        solution_file.parent.mkdir(parents=True)
        solution_content = "# 参考实现\nprint('Hello, World!')"
        solution_file.write_text(solution_content, encoding='utf-8')
        
        learning_manager = Mock()
        
        # 创建测试项目
        test_project = PracticeProject(
            id="project-01",
            title="测试项目",
            description="测试项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/project-01",
            solution_path="solutions/project-01.py"
        )
        
        # 创建测试模块
        test_module = Mock()
        test_module.practice_projects = [test_project]
        test_module.title = "测试模块"
        
        learning_manager.get_module.return_value = test_module
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        result = manager.get_reference_solution("module-01", "project-01")
        
        assert result == solution_content
    
    def test_get_reference_solution_directory(self, tmp_path):
        """测试获取目录形式的参考实现"""
        # 创建参考实现目录
        solution_dir = tmp_path / "solutions" / "project-01"
        solution_dir.mkdir(parents=True)
        
        # 创建多个文件
        (solution_dir / "main.py").write_text("# 主程序\nprint('Main')", encoding='utf-8')
        (solution_dir / "utils.py").write_text("# 工具函数\ndef helper(): pass", encoding='utf-8')
        (solution_dir / "README.md").write_text("# 项目说明", encoding='utf-8')
        
        learning_manager = Mock()
        
        # 创建测试项目
        test_project = PracticeProject(
            id="project-01",
            title="测试项目",
            description="测试项目描述",
            difficulty="beginner",
            requirements=["Python基础"],
            scaffold_path="scaffolds/project-01",
            solution_path="solutions/project-01"
        )
        
        # 创建测试模块
        test_module = Mock()
        test_module.practice_projects = [test_project]
        test_module.title = "测试模块"
        
        learning_manager.get_module.return_value = test_module
        
        manager = PracticeProjectManager(str(tmp_path), learning_manager)
        
        result = manager.get_reference_solution("module-01", "project-01")
        
        # 验证返回的内容包含目录结构和文件内容
        assert "参考实现: 测试项目" in result
        assert "目录结构" in result
        assert "main.py" in result
        assert "utils.py" in result
        assert "# 主程序" in result
        assert "# 工具函数" in result


class TestValidateProject:
    """测试validate_project方法"""
    
    def test_validate_project_nonexistent_path(self, tmp_path):
        """测试验证不存在的项目路径"""
        manager = PracticeProjectManager(str(tmp_path))
        nonexistent_path = tmp_path / "nonexistent"
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.validate_project(str(nonexistent_path))
        
        assert "项目路径不存在" in str(exc_info.value)
    
    def test_validate_project_no_test_files(self, tmp_path):
        """测试项目中没有测试文件"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "main.py").write_text("print('Hello')")
        
        manager = PracticeProjectManager(str(tmp_path))
        result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is False
        assert result.passed_tests == 0
        assert result.total_tests == 0
        assert "没有找到测试文件" in result.errors[0]
        assert len(result.suggestions) > 0
    
    def test_validate_project_with_passing_tests(self, tmp_path):
        """测试项目验证通过"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "test_main.py").write_text("def test_pass(): assert True")
        
        manager = PracticeProjectManager(str(tmp_path))
        
        # 模拟pytest成功执行
        mock_result = MagicMock()
        mock_result.returncode = 0
        mock_result.stdout = "5 passed in 0.1s"
        mock_result.stderr = ""
        
        with patch('subprocess.run', return_value=mock_result):
            result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is True
        assert result.passed_tests == 5
        assert result.total_tests == 5
    
    def test_validate_project_with_failing_tests(self, tmp_path):
        """测试项目验证失败"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "test_main.py").write_text("def test_fail(): assert False")
        
        manager = PracticeProjectManager(str(tmp_path))
        
        # 模拟pytest执行失败
        mock_result = MagicMock()
        mock_result.returncode = 1
        mock_result.stdout = "3 passed, 2 failed in 0.2s\nFAILED test_main.py::test_fail"
        mock_result.stderr = ""
        
        with patch('subprocess.run', return_value=mock_result):
            result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is False
        assert result.passed_tests == 3
        assert result.total_tests == 5
        assert len(result.errors) > 0
        assert len(result.suggestions) > 0
    
    def test_validate_project_timeout(self, tmp_path):
        """测试项目验证超时"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "test_main.py").write_text("def test_timeout(): pass")
        
        manager = PracticeProjectManager(str(tmp_path))
        
        # 模拟超时
        with patch('subprocess.run', side_effect=subprocess.TimeoutExpired('pytest', 60)):
            result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is False
        assert result.passed_tests == 0
        assert result.total_tests == 0
        assert "超时" in result.errors[0]
    
    def test_validate_project_pytest_not_found(self, tmp_path):
        """测试pytest未安装"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "test_main.py").write_text("def test_pass(): pass")
        
        manager = PracticeProjectManager(str(tmp_path))
        
        # 模拟pytest未找到
        with patch('subprocess.run', side_effect=FileNotFoundError("pytest not found")):
            result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is False
        assert "pytest未安装" in result.errors[0]
    
    def test_validate_project_general_error(self, tmp_path):
        """测试验证过程中的一般错误"""
        project_dir = tmp_path / "project"
        project_dir.mkdir()
        (project_dir / "test_main.py").write_text("def test_pass(): pass")
        
        manager = PracticeProjectManager(str(tmp_path))
        
        # 模拟一般错误
        with patch('subprocess.run', side_effect=Exception("Unexpected error")):
            result = manager.validate_project(str(project_dir))
        
        assert result.is_valid is False
        assert "验证错误" in result.errors[0]
