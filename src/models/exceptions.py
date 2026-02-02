"""
Custom exception classes for the Python Backend Learning Plan system.

This module defines specific exception types that can be raised by
various components of the learning plan system.
"""


class LearningPlanError(Exception):
    """
    Base exception class for all learning plan related errors.
    
    This is the parent class for all custom exceptions in the system.
    It provides a consistent interface for error handling.
    """
    
    def __init__(self, message: str, details: str = None):
        """
        Initialize the exception with a message and optional details.
        
        Args:
            message: The main error message
            details: Optional additional details about the error
        """
        super().__init__(message)
        self.message = message
        self.details = details
    
    def __str__(self) -> str:
        """Return a string representation of the error."""
        if self.details:
            return f"{self.message}\nDetails: {self.details}"
        return self.message


class ModuleNotFoundError(LearningPlanError):
    """
    Raised when a requested learning module cannot be found.
    """
    
    def __init__(self, module_id: str):
        super().__init__(
            f"Learning module not found: {module_id}",
            f"The module '{module_id}' does not exist in the learning plan."
        )
        self.module_id = module_id


class DataLoadError(LearningPlanError):
    """
    Raised when there's an error loading learning plan data.
    """
    
    def __init__(self, file_path: str, reason: str):
        super().__init__(
            f"Failed to load data from {file_path}",
            f"Reason: {reason}"
        )
        self.file_path = file_path
        self.reason = reason


class ProgressSaveError(LearningPlanError):
    """
    Raised when there's an error saving progress data.
    """
    
    def __init__(self, file_path: str, reason: str):
        super().__init__(
            f"Failed to save progress to {file_path}",
            f"Reason: {reason}"
        )
        self.file_path = file_path
        self.reason = reason


class CodeExecutionError(LearningPlanError):
    """
    Raised when there's an error executing a code example.
    """
    
    def __init__(self, file_path: str, reason: str):
        super().__init__(
            f"Failed to execute code example: {file_path}",
            f"Reason: {reason}"
        )
        self.file_path = file_path
        self.reason = reason


class ProjectValidationError(LearningPlanError):
    """
    Raised when there's an error validating a practice project.
    """
    
    def __init__(self, project_id: str, reason: str):
        super().__init__(
            f"Failed to validate project: {project_id}",
            f"Reason: {reason}"
        )
        self.project_id = project_id
        self.reason = reason


class PrerequisiteError(LearningPlanError):
    """
    Raised when prerequisites for a module are not met.
    """
    
    def __init__(self, module_id: str, missing_prerequisites: list):
        missing = ", ".join(missing_prerequisites)
        super().__init__(
            f"Prerequisites not met for module: {module_id}",
            f"Missing prerequisites: {missing}"
        )
        self.module_id = module_id
        self.missing_prerequisites = missing_prerequisites