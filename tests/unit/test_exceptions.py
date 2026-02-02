"""
Unit tests for custom exception classes.

Tests the functionality of all custom exception classes in the system.
"""

import pytest
from src.models.exceptions import (
    LearningPlanError,
    ModuleNotFoundError,
    DataLoadError,
    ProgressSaveError,
    CodeExecutionError,
    ProjectValidationError,
    PrerequisiteError
)


class TestLearningPlanError:
    """Test cases for the base LearningPlanError class."""
    
    def test_learning_plan_error_with_message_only(self):
        """Test creating LearningPlanError with message only."""
        error = LearningPlanError("Something went wrong")
        
        assert str(error) == "Something went wrong"
        assert error.message == "Something went wrong"
        assert error.details is None
    
    def test_learning_plan_error_with_details(self):
        """Test creating LearningPlanError with message and details."""
        error = LearningPlanError(
            "Something went wrong",
            "This is additional detail about the error"
        )
        
        expected_str = "Something went wrong\nDetails: This is additional detail about the error"
        assert str(error) == expected_str
        assert error.message == "Something went wrong"
        assert error.details == "This is additional detail about the error"
    
    def test_learning_plan_error_inheritance(self):
        """Test that LearningPlanError inherits from Exception."""
        error = LearningPlanError("Test error")
        
        assert isinstance(error, Exception)
        assert isinstance(error, LearningPlanError)


class TestModuleNotFoundError:
    """Test cases for the ModuleNotFoundError class."""
    
    def test_module_not_found_error_creation(self):
        """Test creating ModuleNotFoundError."""
        error = ModuleNotFoundError("module-01")
        
        assert error.module_id == "module-01"
        assert "Learning module not found: module-01" in str(error)
        assert "The module 'module-01' does not exist" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_module_not_found_error_message_format(self):
        """Test the message format of ModuleNotFoundError."""
        error = ModuleNotFoundError("advanced-web-dev")
        
        assert error.message == "Learning module not found: advanced-web-dev"
        assert "advanced-web-dev" in error.details


class TestDataLoadError:
    """Test cases for the DataLoadError class."""
    
    def test_data_load_error_creation(self):
        """Test creating DataLoadError."""
        error = DataLoadError("/path/to/data.json", "File not found")
        
        assert error.file_path == "/path/to/data.json"
        assert error.reason == "File not found"
        assert "Failed to load data from /path/to/data.json" in str(error)
        assert "Reason: File not found" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_data_load_error_message_format(self):
        """Test the message format of DataLoadError."""
        error = DataLoadError("config.json", "Invalid JSON format")
        
        assert error.message == "Failed to load data from config.json"
        assert error.details == "Reason: Invalid JSON format"


class TestProgressSaveError:
    """Test cases for the ProgressSaveError class."""
    
    def test_progress_save_error_creation(self):
        """Test creating ProgressSaveError."""
        error = ProgressSaveError("/path/to/progress.json", "Permission denied")
        
        assert error.file_path == "/path/to/progress.json"
        assert error.reason == "Permission denied"
        assert "Failed to save progress to /path/to/progress.json" in str(error)
        assert "Reason: Permission denied" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_progress_save_error_message_format(self):
        """Test the message format of ProgressSaveError."""
        error = ProgressSaveError("progress.json", "Disk full")
        
        assert error.message == "Failed to save progress to progress.json"
        assert error.details == "Reason: Disk full"


class TestCodeExecutionError:
    """Test cases for the CodeExecutionError class."""
    
    def test_code_execution_error_creation(self):
        """Test creating CodeExecutionError."""
        error = CodeExecutionError("/path/to/example.py", "Syntax error on line 5")
        
        assert error.file_path == "/path/to/example.py"
        assert error.reason == "Syntax error on line 5"
        assert "Failed to execute code example: /path/to/example.py" in str(error)
        assert "Reason: Syntax error on line 5" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_code_execution_error_message_format(self):
        """Test the message format of CodeExecutionError."""
        error = CodeExecutionError("hello.py", "Module 'requests' not found")
        
        assert error.message == "Failed to execute code example: hello.py"
        assert error.details == "Reason: Module 'requests' not found"


class TestProjectValidationError:
    """Test cases for the ProjectValidationError class."""
    
    def test_project_validation_error_creation(self):
        """Test creating ProjectValidationError."""
        error = ProjectValidationError("project-01", "Tests failed")
        
        assert error.project_id == "project-01"
        assert error.reason == "Tests failed"
        assert "Failed to validate project: project-01" in str(error)
        assert "Reason: Tests failed" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_project_validation_error_message_format(self):
        """Test the message format of ProjectValidationError."""
        error = ProjectValidationError("calculator-project", "Missing test file")
        
        assert error.message == "Failed to validate project: calculator-project"
        assert error.details == "Reason: Missing test file"


class TestPrerequisiteError:
    """Test cases for the PrerequisiteError class."""
    
    def test_prerequisite_error_creation(self):
        """Test creating PrerequisiteError."""
        missing_prereqs = ["module-01", "module-02"]
        error = PrerequisiteError("module-03", missing_prereqs)
        
        assert error.module_id == "module-03"
        assert error.missing_prerequisites == missing_prereqs
        assert "Prerequisites not met for module: module-03" in str(error)
        assert "Missing prerequisites: module-01, module-02" in str(error)
        assert isinstance(error, LearningPlanError)
    
    def test_prerequisite_error_single_missing(self):
        """Test PrerequisiteError with single missing prerequisite."""
        error = PrerequisiteError("module-02", ["module-01"])
        
        assert error.missing_prerequisites == ["module-01"]
        assert "Missing prerequisites: module-01" in str(error)
    
    def test_prerequisite_error_empty_missing(self):
        """Test PrerequisiteError with empty missing prerequisites list."""
        error = PrerequisiteError("module-01", [])
        
        assert error.missing_prerequisites == []
        assert "Missing prerequisites: " in str(error)
    
    def test_prerequisite_error_message_format(self):
        """Test the message format of PrerequisiteError."""
        error = PrerequisiteError("advanced-module", ["basic-module", "intermediate-module"])
        
        assert error.message == "Prerequisites not met for module: advanced-module"
        assert error.details == "Missing prerequisites: basic-module, intermediate-module"


class TestExceptionInheritance:
    """Test cases for exception inheritance hierarchy."""
    
    def test_all_exceptions_inherit_from_learning_plan_error(self):
        """Test that all custom exceptions inherit from LearningPlanError."""
        exceptions = [
            ModuleNotFoundError("test"),
            DataLoadError("test.json", "error"),
            ProgressSaveError("progress.json", "error"),
            CodeExecutionError("code.py", "error"),
            ProjectValidationError("project", "error"),
            PrerequisiteError("module", ["prereq"])
        ]
        
        for exception in exceptions:
            assert isinstance(exception, LearningPlanError)
            assert isinstance(exception, Exception)
    
    def test_exception_can_be_caught_as_learning_plan_error(self):
        """Test that specific exceptions can be caught as LearningPlanError."""
        try:
            raise ModuleNotFoundError("test-module")
        except LearningPlanError as e:
            assert isinstance(e, ModuleNotFoundError)
            assert e.module_id == "test-module"
        
        try:
            raise DataLoadError("test.json", "file not found")
        except LearningPlanError as e:
            assert isinstance(e, DataLoadError)
            assert e.file_path == "test.json"
            assert e.reason == "file not found"