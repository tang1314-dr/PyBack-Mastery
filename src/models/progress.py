"""
Progress tracking data models for the Python Backend Learning Plan system.

This module defines data structures for tracking learner progress through
the learning modules and practice projects.
"""

from dataclasses import dataclass, field
from typing import Set, Dict, Optional
from datetime import datetime


@dataclass
class ModuleProgress:
    """
    Represents the progress of a learner through a specific learning module.
    
    Tracks completion status, completed projects, and timing information
    for a single learning module.
    """
    module_id: str
    status: str = "not_started"  # "not_started", "in_progress", "completed"
    completed_projects: Set[str] = field(default_factory=set)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    def mark_started(self) -> None:
        """Mark this module as started."""
        if self.status == "not_started":
            self.status = "in_progress"
            self.started_at = datetime.now()
    
    def mark_completed(self) -> None:
        """Mark this module as completed."""
        self.status = "completed"
        self.completed_at = datetime.now()
        if self.started_at is None:
            self.started_at = self.completed_at
    
    def add_completed_project(self, project_id: str) -> None:
        """Add a project to the completed projects set."""
        self.completed_projects.add(project_id)
        # If we weren't in progress, mark as started
        if self.status == "not_started":
            self.mark_started()
    
    def is_completed(self) -> bool:
        """Check if this module is completed."""
        return self.status == "completed"
    
    def is_in_progress(self) -> bool:
        """Check if this module is in progress."""
        return self.status == "in_progress"


@dataclass
class LearningProgress:
    """
    Represents the overall learning progress of a learner.
    
    Contains progress information for all modules and provides
    methods to calculate overall completion statistics.
    """
    learner_id: str = "default"
    modules: Dict[str, ModuleProgress] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)
    
    def get_module_progress(self, module_id: str) -> ModuleProgress:
        """Get progress for a specific module, creating if it doesn't exist."""
        if module_id not in self.modules:
            self.modules[module_id] = ModuleProgress(module_id=module_id)
        return self.modules[module_id]
    
    def mark_module_complete(self, module_id: str) -> None:
        """Mark a module as completed."""
        progress = self.get_module_progress(module_id)
        progress.mark_completed()
        self.updated_at = datetime.now()
    
    def mark_project_complete(self, module_id: str, project_id: str) -> None:
        """Mark a project within a module as completed."""
        progress = self.get_module_progress(module_id)
        progress.add_completed_project(project_id)
        self.updated_at = datetime.now()
    
    def get_completed_modules(self) -> Set[str]:
        """Get the set of completed module IDs."""
        return {
            module_id for module_id, progress in self.modules.items()
            if progress.is_completed()
        }
    
    def get_overall_progress(self, total_modules: int) -> float:
        """Calculate overall progress as a percentage."""
        if total_modules == 0:
            return 0.0
        
        completed_count = len(self.get_completed_modules())
        return (completed_count / total_modules) * 100.0
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "learner_id": self.learner_id,
            "modules": {
                module_id: {
                    "module_id": progress.module_id,
                    "status": progress.status,
                    "completed_projects": list(progress.completed_projects),
                    "started_at": progress.started_at.isoformat() if progress.started_at else None,
                    "completed_at": progress.completed_at.isoformat() if progress.completed_at else None
                }
                for module_id, progress in self.modules.items()
            },
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'LearningProgress':
        """Create from dictionary loaded from JSON."""
        progress = cls(
            learner_id=data.get("learner_id", "default"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else datetime.now(),
            updated_at=datetime.fromisoformat(data["updated_at"]) if data.get("updated_at") else datetime.now()
        )
        
        for module_id, module_data in data.get("modules", {}).items():
            module_progress = ModuleProgress(
                module_id=module_data["module_id"],
                status=module_data.get("status", "not_started"),
                completed_projects=set(module_data.get("completed_projects", [])),
                started_at=datetime.fromisoformat(module_data["started_at"]) if module_data.get("started_at") else None,
                completed_at=datetime.fromisoformat(module_data["completed_at"]) if module_data.get("completed_at") else None
            )
            progress.modules[module_id] = module_progress
        
        return progress