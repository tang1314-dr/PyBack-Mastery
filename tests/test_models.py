"""测试核心数据模型"""

import pytest
from datetime import datetime

from src.models import (
    Topic, CodeExample, PracticeProject, LearningModule,
    ModuleProgress, LearningProgress, ExecutionResult, ValidationResult
)


@pytest.mark.unit
class TestTopic:
    """测试Topic数据类"""
    
    def test_topic_creation(self):
        """测试创建知识点"""
        topic = Topic(
            id="topic-01",
            title="Python基础",
            content="学习Python基础语法",
            order=1
        )
        
        assert topic.id == "topic-01"
        assert topic.title == "Python基础"
        assert topic.content == "学习Python基础语法"
        assert topic.order == 1


@pytest.mark.unit
class TestCodeExample:
    """测试CodeExample数据类"""
    
    def test_code_example_creation(self):
        """测试创建代码示例"""
        example = CodeExample(
            id="example-01",
            title="Hello World",
            description="最简单的Python程序",
            file_path="examples/hello.py",
            language="python",
            dependencies=[],
            tags=["basic"]
        )
        
        assert example.id == "example-01"
        assert example.title == "Hello World"
        assert example.description == "最简单的Python程序"
        assert example.file_path == "examples/hello.py"
        assert example.language == "python"
        assert example.dependencies == []
        assert example.tags == ["basic"]
    
    def test_code_example_with_dependencies(self):
        """测试带依赖的代码示例"""
        example = CodeExample(
            id="example-02",
            title="FastAPI示例",
            description="Web框架示例",
            file_path="examples/fastapi_demo.py",
            language="python",
            dependencies=["fastapi", "uvicorn"],
            tags=["web", "api"]
        )
        
        assert len(example.dependencies) == 2
        assert "fastapi" in example.dependencies
        assert "uvicorn" in example.dependencies


@pytest.mark.unit
class TestPracticeProject:
    """测试PracticeProject数据类"""
    
    def test_practice_project_creation(self):
        """测试创建练习项目"""
        project = PracticeProject(
            id="project-01",
            title="计算器",
            description="创建命令行计算器",
            difficulty="beginner",
            requirements=["加减乘除", "错误处理"],
            scaffold_path="projects/calc/scaffold",
            solution_path="projects/calc/solution",
            test_file_path="projects/calc/test.py",
            estimated_hours=2,
            tags=["basic", "math"]
        )
        
        assert project.id == "project-01"
        assert project.title == "计算器"
        assert project.difficulty == "beginner"
        assert len(project.requirements) == 2
        assert project.scaffold_path == "projects/calc/scaffold"
        assert project.solution_path == "projects/calc/solution"
        assert project.test_file_path == "projects/calc/test.py"
        assert project.estimated_hours == 2
        assert len(project.tags) == 2


@pytest.mark.unit
class TestLearningModule:
    """测试LearningModule数据类"""
    
    def test_learning_module_creation(self):
        """测试创建学习模块"""
        module = LearningModule(
            id="module-01",
            title="Python基础",
            description="学习Python基础",
            order=1,
            prerequisites=[],
            learning_objectives=["掌握基本语法", "理解数据类型"],
            estimated_hours=10
        )
        
        assert module.id == "module-01"
        assert module.title == "Python基础"
        assert module.order == 1
        assert module.prerequisites == []
        assert len(module.learning_objectives) == 2
        assert module.estimated_hours == 10
        assert len(module.topics) == 0
        assert len(module.code_examples) == 0
        assert len(module.practice_projects) == 0
    
    def test_add_topic(self, sample_learning_module, sample_topic):
        """测试添加知识点"""
        initial_count = len(sample_learning_module.topics)
        
        new_topic = Topic(
            id="topic-02",
            title="新知识点",
            content="新内容",
            order=2
        )
        sample_learning_module.add_topic(new_topic)
        
        assert len(sample_learning_module.topics) == initial_count + 1
        assert new_topic in sample_learning_module.topics
    
    def test_add_code_example(self, sample_learning_module):
        """测试添加代码示例"""
        initial_count = len(sample_learning_module.code_examples)
        
        new_example = CodeExample(
            id="example-02",
            title="新示例",
            description="新示例描述",
            file_path="examples/new.py",
            language="python",
            dependencies=[],
            tags=[]
        )
        sample_learning_module.add_code_example(new_example)
        
        assert len(sample_learning_module.code_examples) == initial_count + 1
        assert new_example in sample_learning_module.code_examples
    
    def test_add_practice_project(self, sample_learning_module):
        """测试添加练习项目"""
        initial_count = len(sample_learning_module.practice_projects)
        
        new_project = PracticeProject(
            id="project-02",
            title="新项目",
            description="新项目描述",
            difficulty="intermediate",
            requirements=["需求1"],
            scaffold_path="path/scaffold",
            solution_path="path/solution",
            tags=[]
        )
        sample_learning_module.add_practice_project(new_project)
        
        assert len(sample_learning_module.practice_projects) == initial_count + 1
        assert new_project in sample_learning_module.practice_projects
    
    def test_get_content(self, sample_learning_module):
        """测试获取模块内容"""
        content = sample_learning_module.get_content()
        
        assert isinstance(content, dict)
        assert content["id"] == sample_learning_module.id
        assert content["title"] == sample_learning_module.title
        assert content["description"] == sample_learning_module.description
        assert content["order"] == sample_learning_module.order
        assert "learning_objectives" in content
        assert "estimated_hours" in content
        assert "topics" in content
        assert "code_examples" in content
        assert "practice_projects" in content
        assert isinstance(content["topics"], list)
        assert isinstance(content["code_examples"], list)
        assert isinstance(content["practice_projects"], list)


@pytest.mark.unit
class TestModuleProgress:
    """测试ModuleProgress数据类"""
    
    def test_module_progress_creation(self):
        """测试创建模块进度"""
        progress = ModuleProgress(
            module_id="module-01",
            status="in_progress",
            completed_projects={"project-01"},
            started_at=datetime(2024, 1, 1, 10, 0, 0)
        )
        
        assert progress.module_id == "module-01"
        assert progress.status == "in_progress"
        assert "project-01" in progress.completed_projects
        assert progress.started_at == datetime(2024, 1, 1, 10, 0, 0)
        assert progress.completed_at is None
    
    def test_module_progress_default_values(self):
        """测试模块进度默认值"""
        progress = ModuleProgress(
            module_id="module-01",
            status="not_started"
        )
        
        assert len(progress.completed_projects) == 0
        assert progress.started_at is None
        assert progress.completed_at is None


@pytest.mark.unit
class TestLearningProgress:
    """测试LearningProgress数据类"""
    
    def test_learning_progress_creation(self):
        """测试创建学习进度"""
        progress = LearningProgress(
            learner_id="learner-01"
        )
        
        assert progress.learner_id == "learner-01"
        assert isinstance(progress.modules, dict)
        assert len(progress.modules) == 0
        assert isinstance(progress.created_at, datetime)
        assert isinstance(progress.updated_at, datetime)


@pytest.mark.unit
class TestExecutionResult:
    """测试ExecutionResult数据类"""
    
    def test_execution_result_success(self):
        """测试成功的执行结果"""
        result = ExecutionResult(
            success=True,
            output="Hello, World!",
            error=None,
            execution_time=0.5
        )
        
        assert result.success is True
        assert result.output == "Hello, World!"
        assert result.error is None
        assert result.execution_time == 0.5
    
    def test_execution_result_failure(self):
        """测试失败的执行结果"""
        result = ExecutionResult(
            success=False,
            output="",
            error="SyntaxError: invalid syntax",
            execution_time=0.1
        )
        
        assert result.success is False
        assert result.output == ""
        assert result.error == "SyntaxError: invalid syntax"


@pytest.mark.unit
class TestValidationResult:
    """测试ValidationResult数据类"""
    
    def test_validation_result_valid(self):
        """测试有效的验证结果"""
        result = ValidationResult(
            is_valid=True,
            passed_tests=10,
            total_tests=10,
            errors=[],
            suggestions=[]
        )
        
        assert result.is_valid is True
        assert result.passed_tests == 10
        assert result.total_tests == 10
        assert len(result.errors) == 0
        assert len(result.suggestions) == 0
    
    def test_validation_result_invalid(self):
        """测试无效的验证结果"""
        result = ValidationResult(
            is_valid=False,
            passed_tests=8,
            total_tests=10,
            errors=["测试1失败", "测试2失败"],
            suggestions=["检查输入验证", "添加错误处理"]
        )
        
        assert result.is_valid is False
        assert result.passed_tests == 8
        assert result.total_tests == 10
        assert len(result.errors) == 2
        assert len(result.suggestions) == 2
