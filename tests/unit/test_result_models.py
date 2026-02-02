"""
Unit tests for result models.

Tests the functionality of ExecutionResult and ValidationResult classes.
"""

import pytest
from src.models import ExecutionResult, ValidationResult


class TestExecutionResult:
    """Test cases for the ExecutionResult class."""
    
    def test_execution_result_creation(self):
        """Test creating an execution result with default values."""
        result = ExecutionResult(success=True)
        
        assert result.success is True
        assert result.output == ""
        assert result.error is None
        assert result.execution_time == 0.0
        assert result.return_code == 0
    
    def test_execution_result_with_all_fields(self):
        """Test creating an execution result with all fields."""
        result = ExecutionResult(
            success=False,
            output="Hello World",
            error="ImportError: module not found",
            execution_time=1.5,
            return_code=1
        )
        
        assert result.success is False
        assert result.output == "Hello World"
        assert result.error == "ImportError: module not found"
        assert result.execution_time == 1.5
        assert result.return_code == 1
    
    def test_is_successful_true(self):
        """Test is_successful method when execution is successful."""
        result = ExecutionResult(success=True, return_code=0)
        
        assert result.is_successful() is True
    
    def test_is_successful_false_due_to_success_flag(self):
        """Test is_successful method when success flag is False."""
        result = ExecutionResult(success=False, return_code=0)
        
        assert result.is_successful() is False
    
    def test_is_successful_false_due_to_return_code(self):
        """Test is_successful method when return code is non-zero."""
        result = ExecutionResult(success=True, return_code=1)
        
        assert result.is_successful() is False
    
    def test_get_display_output_successful(self):
        """Test get_display_output for successful execution."""
        result = ExecutionResult(
            success=True,
            output="Hello World\n42",
            execution_time=0.5
        )
        
        display = result.get_display_output()
        
        assert "✓ Execution successful" in display
        assert "(0.50s)" in display
        assert "Hello World\n42" in display
    
    def test_get_display_output_failed_with_error(self):
        """Test get_display_output for failed execution with error."""
        result = ExecutionResult(
            success=False,
            output="Some output",
            error="ImportError: module not found",
            execution_time=0.2
        )
        
        display = result.get_display_output()
        
        assert "✗ Execution failed" in display
        assert "(0.20s)" in display
        assert "Error: ImportError: module not found" in display
        assert "Output: Some output" in display
    
    def test_get_display_output_failed_without_error(self):
        """Test get_display_output for failed execution without specific error."""
        result = ExecutionResult(
            success=False,
            output="Some output",
            execution_time=1.0
        )
        
        display = result.get_display_output()
        
        assert "✗ Execution failed" in display
        assert "(1.00s)" in display
        assert "Error: Unknown error" in display
        assert "Output: Some output" in display


class TestValidationResult:
    """Test cases for the ValidationResult class."""
    
    def test_validation_result_creation(self):
        """Test creating a validation result with default values."""
        result = ValidationResult(is_valid=True)
        
        assert result.is_valid is True
        assert result.passed_tests == 0
        assert result.total_tests == 0
        assert result.errors == []
        assert result.suggestions == []
        assert result.details == ""
    
    def test_validation_result_with_all_fields(self):
        """Test creating a validation result with all fields."""
        result = ValidationResult(
            is_valid=False,
            passed_tests=2,
            total_tests=5,
            errors=["Test 1 failed", "Test 3 failed"],
            suggestions=["Add error handling", "Improve documentation"],
            details="Detailed test output here"
        )
        
        assert result.is_valid is False
        assert result.passed_tests == 2
        assert result.total_tests == 5
        assert result.errors == ["Test 1 failed", "Test 3 failed"]
        assert result.suggestions == ["Add error handling", "Improve documentation"]
        assert result.details == "Detailed test output here"
    
    def test_get_success_rate_zero_tests(self):
        """Test get_success_rate with zero total tests."""
        result = ValidationResult(is_valid=True, passed_tests=0, total_tests=0)
        
        assert result.get_success_rate() == 0.0
    
    def test_get_success_rate_calculation(self):
        """Test get_success_rate calculation."""
        result = ValidationResult(is_valid=False, passed_tests=3, total_tests=5)
        
        assert result.get_success_rate() == 60.0  # 3/5 * 100
    
    def test_get_success_rate_all_passed(self):
        """Test get_success_rate when all tests pass."""
        result = ValidationResult(is_valid=True, passed_tests=10, total_tests=10)
        
        assert result.get_success_rate() == 100.0
    
    def test_add_error(self):
        """Test adding an error message."""
        result = ValidationResult(is_valid=True)
        
        result.add_error("First error")
        result.add_error("Second error")
        
        assert len(result.errors) == 2
        assert "First error" in result.errors
        assert "Second error" in result.errors
    
    def test_add_suggestion(self):
        """Test adding a suggestion."""
        result = ValidationResult(is_valid=True)
        
        result.add_suggestion("First suggestion")
        result.add_suggestion("Second suggestion")
        
        assert len(result.suggestions) == 2
        assert "First suggestion" in result.suggestions
        assert "Second suggestion" in result.suggestions
    
    def test_get_display_summary_valid_no_tests(self):
        """Test get_display_summary for valid result with no tests."""
        result = ValidationResult(is_valid=True)
        
        summary = result.get_display_summary()
        
        assert "✓ Valid (0/0 tests passed)" in summary
    
    def test_get_display_summary_valid_with_tests(self):
        """Test get_display_summary for valid result with tests."""
        result = ValidationResult(
            is_valid=True,
            passed_tests=5,
            total_tests=5
        )
        
        summary = result.get_display_summary()
        
        assert "✓ Valid (5/5 tests passed)" in summary
    
    def test_get_display_summary_invalid_with_errors(self):
        """Test get_display_summary for invalid result with errors."""
        result = ValidationResult(
            is_valid=False,
            passed_tests=2,
            total_tests=5,
            errors=["Test 1 failed", "Test 3 failed"]
        )
        
        summary = result.get_display_summary()
        
        assert "✗ Invalid (2/5 tests passed)" in summary
        assert "Errors:" in summary
        assert "• Test 1 failed" in summary
        assert "• Test 3 failed" in summary
    
    def test_get_display_summary_with_suggestions(self):
        """Test get_display_summary with suggestions."""
        result = ValidationResult(
            is_valid=False,
            passed_tests=3,
            total_tests=5,
            suggestions=["Add error handling", "Improve documentation"]
        )
        
        summary = result.get_display_summary()
        
        assert "Suggestions:" in summary
        assert "• Add error handling" in summary
        assert "• Improve documentation" in summary
    
    def test_get_display_summary_with_details(self):
        """Test get_display_summary with details."""
        result = ValidationResult(
            is_valid=True,
            passed_tests=5,
            total_tests=5,
            details="All tests passed successfully.\nNo issues found."
        )
        
        summary = result.get_display_summary()
        
        assert "Details:" in summary
        assert "All tests passed successfully." in summary
        assert "No issues found." in summary
    
    def test_get_display_summary_complete(self):
        """Test get_display_summary with all components."""
        result = ValidationResult(
            is_valid=False,
            passed_tests=2,
            total_tests=4,
            errors=["Syntax error in line 10"],
            suggestions=["Fix the syntax error"],
            details="Test execution completed with errors."
        )
        
        summary = result.get_display_summary()
        
        # Check all sections are present
        assert "✗ Invalid (2/4 tests passed)" in summary
        assert "Errors:" in summary
        assert "• Syntax error in line 10" in summary
        assert "Suggestions:" in summary
        assert "• Fix the syntax error" in summary
        assert "Details:" in summary
        assert "Test execution completed with errors." in summary