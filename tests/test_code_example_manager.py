"""测试代码示例管理器"""

import pytest
import tempfile
from pathlib import Path

from src.code_example_manager import CodeExampleManager
from src.models import CodeExample, ExecutionResult
from src.exceptions import LearningPlanError


@pytest.fixture
def temp_examples_dir(tmp_path: Path) -> Path:
    """创建临时示例目录"""
    examples_dir = tmp_path / "examples"
    examples_dir.mkdir()
    return examples_dir


@pytest.fixture
def code_example_manager(temp_examples_dir: Path) -> CodeExampleManager:
    """创建代码示例管理器实例"""
    return CodeExampleManager(str(temp_examples_dir))


@pytest.fixture
def simple_example(temp_examples_dir: Path) -> CodeExample:
    """创建一个简单的可运行代码示例"""
    # 创建一个简单的Python文件
    example_file = temp_examples_dir / "hello.py"
    example_file.write_text('print("Hello, World!")')
    
    return CodeExample(
        id="example-01",
        title="Hello World",
        description="最简单的Python程序",
        file_path="hello.py",
        language="python",
        dependencies=[],
        tags=["basic"]
    )


@pytest.fixture
def error_example(temp_examples_dir: Path) -> CodeExample:
    """创建一个会产生错误的代码示例"""
    # 创建一个会抛出异常的Python文件
    example_file = temp_examples_dir / "error.py"
    example_file.write_text('raise ValueError("This is an error")')
    
    return CodeExample(
        id="example-02",
        title="Error Example",
        description="会产生错误的示例",
        file_path="error.py",
        language="python",
        dependencies=[],
        tags=["error"]
    )


@pytest.fixture
def timeout_example(temp_examples_dir: Path) -> CodeExample:
    """创建一个会超时的代码示例"""
    # 创建一个会长时间运行的Python文件
    example_file = temp_examples_dir / "timeout.py"
    example_file.write_text('''
import time
time.sleep(60)  # 睡眠60秒，超过30秒超时限制
print("This should not be printed")
''')
    
    return CodeExample(
        id="example-03",
        title="Timeout Example",
        description="会超时的示例",
        file_path="timeout.py",
        language="python",
        dependencies=[],
        tags=["timeout"]
    )


class TestCodeExampleManagerInit:
    """测试CodeExampleManager初始化"""
    
    def test_init_with_existing_directory(self, temp_examples_dir: Path):
        """测试使用存在的目录初始化"""
        manager = CodeExampleManager(str(temp_examples_dir))
        
        assert manager.examples_path == str(temp_examples_dir)
        assert manager.examples_root == temp_examples_dir
        assert manager.examples_root.exists()
    
    def test_init_with_nonexistent_directory(self, tmp_path: Path):
        """测试使用不存在的目录初始化（应该记录警告但不抛出异常）"""
        nonexistent_dir = tmp_path / "nonexistent"
        manager = CodeExampleManager(str(nonexistent_dir))
        
        assert manager.examples_path == str(nonexistent_dir)
        assert not manager.examples_root.exists()


class TestRunExample:
    """测试运行代码示例"""
    
    def test_run_simple_example_success(
        self, 
        code_example_manager: CodeExampleManager,
        simple_example: CodeExample
    ):
        """测试运行简单的成功示例"""
        result = code_example_manager.run_example(simple_example)
        
        assert isinstance(result, ExecutionResult)
        assert result.success is True
        assert "Hello, World!" in result.output
        assert result.error is None
        assert result.execution_time > 0
    
    def test_run_example_with_error(
        self,
        code_example_manager: CodeExampleManager,
        error_example: CodeExample
    ):
        """测试运行会产生错误的示例"""
        result = code_example_manager.run_example(error_example)
        
        assert isinstance(result, ExecutionResult)
        assert result.success is False
        assert result.error is not None
        assert "ValueError" in result.error
        assert "This is an error" in result.error
        assert result.execution_time > 0
    
    def test_run_example_timeout(
        self,
        code_example_manager: CodeExampleManager,
        timeout_example: CodeExample
    ):
        """测试运行超时的示例"""
        result = code_example_manager.run_example(timeout_example)
        
        assert isinstance(result, ExecutionResult)
        assert result.success is False
        assert result.error is not None
        assert "超时" in result.error
        # 执行时间应该接近30秒（超时限制）
        assert result.execution_time >= 30
    
    def test_run_example_file_not_found(
        self,
        code_example_manager: CodeExampleManager
    ):
        """测试运行不存在的文件"""
        nonexistent_example = CodeExample(
            id="example-99",
            title="Nonexistent Example",
            description="不存在的示例",
            file_path="nonexistent.py",
            language="python",
            dependencies=[],
            tags=[]
        )
        
        with pytest.raises(LearningPlanError) as exc_info:
            code_example_manager.run_example(nonexistent_example)
        
        assert "不存在" in str(exc_info.value)
    
    def test_run_example_with_output(
        self,
        code_example_manager: CodeExampleManager,
        temp_examples_dir: Path
    ):
        """测试运行有多行输出的示例"""
        # 创建一个有多行输出的示例
        example_file = temp_examples_dir / "multiline.py"
        example_file.write_text('''
print("Line 1")
print("Line 2")
print("Line 3")
''')
        
        example = CodeExample(
            id="example-04",
            title="Multiline Example",
            description="多行输出示例",
            file_path="multiline.py",
            language="python",
            dependencies=[],
            tags=[]
        )
        
        result = code_example_manager.run_example(example)
        
        assert result.success is True
        assert "Line 1" in result.output
        assert "Line 2" in result.output
        assert "Line 3" in result.output


class TestValidateExample:
    """测试验证代码示例"""
    
    def test_validate_successful_example(
        self,
        code_example_manager: CodeExampleManager,
        simple_example: CodeExample
    ):
        """测试验证成功的示例"""
        is_valid = code_example_manager.validate_example(simple_example)
        
        assert is_valid is True
    
    def test_validate_failed_example(
        self,
        code_example_manager: CodeExampleManager,
        error_example: CodeExample
    ):
        """测试验证失败的示例"""
        is_valid = code_example_manager.validate_example(error_example)
        
        assert is_valid is False
    
    def test_validate_nonexistent_example(
        self,
        code_example_manager: CodeExampleManager
    ):
        """测试验证不存在的示例"""
        nonexistent_example = CodeExample(
            id="example-99",
            title="Nonexistent Example",
            description="不存在的示例",
            file_path="nonexistent.py",
            language="python",
            dependencies=[],
            tags=[]
        )
        
        is_valid = code_example_manager.validate_example(nonexistent_example)
        
        assert is_valid is False


class TestGetExample:
    """测试获取代码示例"""
    
    def test_get_example_returns_none(
        self,
        code_example_manager: CodeExampleManager
    ):
        """测试get_example方法（当前实现返回None）"""
        result = code_example_manager.get_example("module-01", "example-01")
        
        # 当前实现返回None，因为需要与LearningPlanManager集成
        assert result is None


class TestListExamples:
    """测试列出代码示例"""
    
    def test_list_examples_returns_empty_list(
        self,
        code_example_manager: CodeExampleManager
    ):
        """测试list_examples方法（当前实现返回空列表）"""
        result = code_example_manager.list_examples("module-01")
        
        # 当前实现返回空列表，因为需要与LearningPlanManager集成
        assert result == []


class TestErrorHandling:
    """测试错误处理"""
    
    def test_run_example_handles_unexpected_errors(
        self,
        code_example_manager: CodeExampleManager,
        temp_examples_dir: Path
    ):
        """测试处理意外错误"""
        # 创建一个会导致系统错误的示例
        example_file = temp_examples_dir / "system_error.py"
        example_file.write_text('import sys; sys.exit(1)')
        
        example = CodeExample(
            id="example-05",
            title="System Error Example",
            description="系统错误示例",
            file_path="system_error.py",
            language="python",
            dependencies=[],
            tags=[]
        )
        
        result = code_example_manager.run_example(example)
        
        # 应该返回失败结果而不是抛出异常
        assert result.success is False
        assert result.error is not None
