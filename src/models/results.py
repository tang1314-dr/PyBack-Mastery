"""
Result data models for the Python Backend Learning Plan system.

This module defines data structures for representing the results of
code execution and project validation operations.
"""

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class ExecutionResult:
    """
    Represents the result of executing a code example.
    
    Contains information about whether the execution was successful,
    the output produced, any errors encountered, and timing information.
    """
    success: bool
    output: str = ""
    error: Optional[str] = None
    execution_time: float = 0.0
    return_code: int = 0
    
    def is_successful(self) -> bool:
        """Check if the execution was successful."""
        return self.success and self.return_code == 0
    
    def get_display_output(self) -> str:
        """Get formatted output for display to user."""
        if self.success:
            return f"✓ Execution successful ({self.execution_time:.2f}s)\n{self.output}"
        else:
            error_msg = self.error or "Unknown error"
            return f"✗ Execution failed ({self.execution_time:.2f}s)\nError: {error_msg}\nOutput: {self.output}"


@dataclass
class ValidationResult:
    """
    Represents the result of validating a practice project.
    
    Contains information about test results, validation status,
    and suggestions for improvement.
    """
    is_valid: bool
    passed_tests: int = 0
    total_tests: int = 0
    errors: List[str] = field(default_factory=list)
    suggestions: List[str] = field(default_factory=list)
    details: str = ""
    
    def get_success_rate(self) -> float:
        """Get the test success rate as a percentage."""
        if self.total_tests == 0:
            return 0.0
        return (self.passed_tests / self.total_tests) * 100.0
    
    def add_error(self, error: str) -> None:
        """Add an error message."""
        self.errors.append(error)
    
    def add_suggestion(self, suggestion: str) -> None:
        """Add a suggestion for improvement."""
        self.suggestions.append(suggestion)
    
    def get_display_summary(self) -> str:
        """Get formatted summary for display to user."""
        status = "✓ Valid" if self.is_valid else "✗ Invalid"
        test_info = f"({self.passed_tests}/{self.total_tests} tests passed)"
        
        summary = f"{status} {test_info}"
        
        if self.errors:
            summary += f"\n\nErrors:\n" + "\n".join(f"  • {error}" for error in self.errors)
        
        if self.suggestions:
            summary += f"\n\nSuggestions:\n" + "\n".join(f"  • {suggestion}" for suggestion in self.suggestions)
        
        if self.details:
            summary += f"\n\nDetails:\n{self.details}"
        
        return summary