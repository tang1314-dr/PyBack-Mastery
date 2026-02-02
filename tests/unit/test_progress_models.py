"""
Unit tests for progress tracking models.

Tests the functionality of ModuleProgress and LearningProgress classes.
"""

import pytest
from datetime import datetime
from src.models import ModuleProgress, LearningProgress


class TestModuleProgress:
    """Test cases for the ModuleProgress class."""
    
    def test_module_progress_creation(self):
        """Test creating a module progress with default values."""
        progress = ModuleProgress(module_id="module-01")
        
        assert progress.module_id == "module-01"
        assert progress.status == "not_started"
        assert progress.completed_projects == set()
        assert progress.started_at is None
        assert progress.completed_at is None
    
    def test_mark_started(self):
        """Test marking a module as started."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.mark_started()
        
        assert progress.status == "in_progress"
        assert progress.started_at is not None
        assert isinstance(progress.started_at, datetime)
        assert progress.completed_at is None
    
    def test_mark_started_idempotent(self):
        """Test that marking started multiple times doesn't change started_at."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.mark_started()
        first_started_at = progress.started_at
        
        progress.mark_started()
        
        assert progress.started_at == first_started_at
        assert progress.status == "in_progress"
    
    def test_mark_completed(self):
        """Test marking a module as completed."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.mark_completed()
        
        assert progress.status == "completed"
        assert progress.completed_at is not None
        assert isinstance(progress.completed_at, datetime)
        # If not started before, started_at should be set to completed_at
        assert progress.started_at == progress.completed_at
    
    def test_mark_completed_after_started(self):
        """Test marking a module as completed after it was started."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.mark_started()
        started_at = progress.started_at
        
        progress.mark_completed()
        
        assert progress.status == "completed"
        assert progress.started_at == started_at  # Should not change
        assert progress.completed_at is not None
        assert progress.completed_at != progress.started_at
    
    def test_add_completed_project(self):
        """Test adding a completed project."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.add_completed_project("project-01")
        
        assert "project-01" in progress.completed_projects
        assert progress.status == "in_progress"  # Should auto-start
        assert progress.started_at is not None
    
    def test_add_multiple_completed_projects(self):
        """Test adding multiple completed projects."""
        progress = ModuleProgress(module_id="module-01")
        
        progress.add_completed_project("project-01")
        progress.add_completed_project("project-02")
        progress.add_completed_project("project-01")  # Duplicate should be ignored
        
        assert len(progress.completed_projects) == 2
        assert "project-01" in progress.completed_projects
        assert "project-02" in progress.completed_projects
    
    def test_is_completed(self):
        """Test the is_completed method."""
        progress = ModuleProgress(module_id="module-01")
        
        assert not progress.is_completed()
        
        progress.mark_started()
        assert not progress.is_completed()
        
        progress.mark_completed()
        assert progress.is_completed()
    
    def test_is_in_progress(self):
        """Test the is_in_progress method."""
        progress = ModuleProgress(module_id="module-01")
        
        assert not progress.is_in_progress()
        
        progress.mark_started()
        assert progress.is_in_progress()
        
        progress.mark_completed()
        assert not progress.is_in_progress()


class TestLearningProgress:
    """Test cases for the LearningProgress class."""
    
    def test_learning_progress_creation(self):
        """Test creating a learning progress with default values."""
        progress = LearningProgress()
        
        assert progress.learner_id == "default"
        assert progress.modules == {}
        assert isinstance(progress.created_at, datetime)
        assert isinstance(progress.updated_at, datetime)
    
    def test_learning_progress_with_learner_id(self):
        """Test creating a learning progress with specific learner ID."""
        progress = LearningProgress(learner_id="test-learner")
        
        assert progress.learner_id == "test-learner"
    
    def test_get_module_progress_creates_if_not_exists(self):
        """Test that get_module_progress creates progress if it doesn't exist."""
        progress = LearningProgress()
        
        module_progress = progress.get_module_progress("module-01")
        
        assert module_progress.module_id == "module-01"
        assert "module-01" in progress.modules
        assert progress.modules["module-01"] == module_progress
    
    def test_get_module_progress_returns_existing(self):
        """Test that get_module_progress returns existing progress."""
        progress = LearningProgress()
        
        # Create initial progress
        first_call = progress.get_module_progress("module-01")
        first_call.mark_started()
        
        # Get it again
        second_call = progress.get_module_progress("module-01")
        
        assert first_call is second_call
        assert second_call.status == "in_progress"
    
    def test_mark_module_complete(self):
        """Test marking a module as completed."""
        progress = LearningProgress()
        initial_updated_at = progress.updated_at
        
        progress.mark_module_complete("module-01")
        
        module_progress = progress.modules["module-01"]
        assert module_progress.status == "completed"
        assert progress.updated_at > initial_updated_at
    
    def test_mark_project_complete(self):
        """Test marking a project as completed."""
        progress = LearningProgress()
        initial_updated_at = progress.updated_at
        
        progress.mark_project_complete("module-01", "project-01")
        
        module_progress = progress.modules["module-01"]
        assert "project-01" in module_progress.completed_projects
        assert module_progress.status == "in_progress"
        assert progress.updated_at > initial_updated_at
    
    def test_get_completed_modules(self):
        """Test getting completed modules."""
        progress = LearningProgress()
        
        # Initially no completed modules
        assert progress.get_completed_modules() == set()
        
        # Mark some modules as completed
        progress.mark_module_complete("module-01")
        progress.mark_module_complete("module-03")
        
        # Mark one as in progress only
        progress.mark_project_complete("module-02", "project-01")
        
        completed = progress.get_completed_modules()
        assert completed == {"module-01", "module-03"}
    
    def test_get_overall_progress_zero_modules(self):
        """Test overall progress calculation with zero total modules."""
        progress = LearningProgress()
        
        overall = progress.get_overall_progress(total_modules=0)
        
        assert overall == 0.0
    
    def test_get_overall_progress_calculation(self):
        """Test overall progress calculation."""
        progress = LearningProgress()
        
        # No completed modules
        overall = progress.get_overall_progress(total_modules=5)
        assert overall == 0.0
        
        # Complete 2 out of 5 modules
        progress.mark_module_complete("module-01")
        progress.mark_module_complete("module-02")
        
        overall = progress.get_overall_progress(total_modules=5)
        assert overall == 40.0  # 2/5 * 100
        
        # Complete all modules
        progress.mark_module_complete("module-03")
        progress.mark_module_complete("module-04")
        progress.mark_module_complete("module-05")
        
        overall = progress.get_overall_progress(total_modules=5)
        assert overall == 100.0
    
    def test_to_dict(self):
        """Test converting learning progress to dictionary."""
        progress = LearningProgress(learner_id="test-learner")
        progress.mark_module_complete("module-01")
        progress.mark_project_complete("module-02", "project-01")
        
        data = progress.to_dict()
        
        assert data["learner_id"] == "test-learner"
        assert "created_at" in data
        assert "updated_at" in data
        assert "modules" in data
        
        # Check module data
        assert "module-01" in data["modules"]
        assert "module-02" in data["modules"]
        
        module_01_data = data["modules"]["module-01"]
        assert module_01_data["status"] == "completed"
        assert module_01_data["completed_projects"] == []
        
        module_02_data = data["modules"]["module-02"]
        assert module_02_data["status"] == "in_progress"
        assert module_02_data["completed_projects"] == ["project-01"]
    
    def test_from_dict(self):
        """Test creating learning progress from dictionary."""
        data = {
            "learner_id": "test-learner",
            "created_at": "2024-01-01T10:00:00",
            "updated_at": "2024-01-01T11:00:00",
            "modules": {
                "module-01": {
                    "module_id": "module-01",
                    "status": "completed",
                    "completed_projects": ["project-01"],
                    "started_at": "2024-01-01T10:00:00",
                    "completed_at": "2024-01-01T10:30:00"
                },
                "module-02": {
                    "module_id": "module-02",
                    "status": "in_progress",
                    "completed_projects": [],
                    "started_at": "2024-01-01T10:45:00",
                    "completed_at": None
                }
            }
        }
        
        progress = LearningProgress.from_dict(data)
        
        assert progress.learner_id == "test-learner"
        assert progress.created_at == datetime.fromisoformat("2024-01-01T10:00:00")
        assert progress.updated_at == datetime.fromisoformat("2024-01-01T11:00:00")
        
        # Check modules
        assert len(progress.modules) == 2
        
        module_01 = progress.modules["module-01"]
        assert module_01.status == "completed"
        assert module_01.completed_projects == {"project-01"}
        assert module_01.started_at == datetime.fromisoformat("2024-01-01T10:00:00")
        assert module_01.completed_at == datetime.fromisoformat("2024-01-01T10:30:00")
        
        module_02 = progress.modules["module-02"]
        assert module_02.status == "in_progress"
        assert module_02.completed_projects == set()
        assert module_02.started_at == datetime.fromisoformat("2024-01-01T10:45:00")
        assert module_02.completed_at is None
    
    def test_from_dict_with_missing_fields(self):
        """Test creating learning progress from dictionary with missing optional fields."""
        data = {
            "modules": {
                "module-01": {
                    "module_id": "module-01"
                }
            }
        }
        
        progress = LearningProgress.from_dict(data)
        
        assert progress.learner_id == "default"  # default value
        assert isinstance(progress.created_at, datetime)
        assert isinstance(progress.updated_at, datetime)
        
        module_01 = progress.modules["module-01"]
        assert module_01.status == "not_started"  # default value
        assert module_01.completed_projects == set()  # default empty set