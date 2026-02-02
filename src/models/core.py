"""
Core data models for the Python Backend Learning Plan system.

This module defines the fundamental data structures used throughout the system,
including learning modules, topics, code examples, and practice projects.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Set, Dict, Any
from datetime import datetime


@dataclass
class Topic:
    """
    Represents a knowledge point within a learning module.
    
    A topic contains specific information about a concept or skill
    that the learner needs to understand.
    """
    id: str
    title: str
    content: str
    order: int


@dataclass
class CodeExample:
    """
    Represents a runnable code example that demonstrates specific concepts.
    
    Code examples are used to show practical implementation of the concepts
    taught in the learning modules.
    """
    id: str
    title: str
    description: str
    file_path: str
    language: str = "python"
    dependencies: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)


@dataclass
class PracticeProject:
    """
    Represents a hands-on practice project for a learning module.
    
    Practice projects allow learners to apply their knowledge by building
    real applications or solving practical problems.
    """
    id: str
    title: str
    description: str
    difficulty: str  # "beginner", "intermediate", "advanced"
    requirements: List[str] = field(default_factory=list)
    scaffold_path: str = ""
    solution_path: str = ""
    test_file_path: Optional[str] = None
    estimated_hours: int = 1
    tags: List[str] = field(default_factory=list)


@dataclass
class LearningModule:
    """
    Represents a complete learning module in the learning plan.
    
    A learning module is a self-contained unit of learning that covers
    a specific topic or set of related topics in Python backend development.
    """
    id: str
    title: str
    description: str
    order: int
    prerequisites: List[str] = field(default_factory=list)
    learning_objectives: List[str] = field(default_factory=list)
    estimated_hours: int = 1
    topics: List[Topic] = field(default_factory=list)
    code_examples: List[CodeExample] = field(default_factory=list)
    practice_projects: List[PracticeProject] = field(default_factory=list)
    
    def add_topic(self, topic: Topic) -> None:
        """Add a knowledge point to this module."""
        self.topics.append(topic)
        # Sort topics by order
        self.topics.sort(key=lambda t: t.order)
    
    def add_code_example(self, example: CodeExample) -> None:
        """Add a code example to this module."""
        self.code_examples.append(example)
    
    def add_practice_project(self, project: PracticeProject) -> None:
        """Add a practice project to this module."""
        self.practice_projects.append(project)
    
    def get_content(self) -> Dict[str, Any]:
        """Get the complete content of this module."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "order": self.order,
            "prerequisites": self.prerequisites,
            "learning_objectives": self.learning_objectives,
            "estimated_hours": self.estimated_hours,
            "topics": [
                {
                    "id": topic.id,
                    "title": topic.title,
                    "content": topic.content,
                    "order": topic.order
                }
                for topic in self.topics
            ],
            "code_examples": [
                {
                    "id": example.id,
                    "title": example.title,
                    "description": example.description,
                    "file_path": example.file_path,
                    "language": example.language,
                    "dependencies": example.dependencies,
                    "tags": example.tags
                }
                for example in self.code_examples
            ],
            "practice_projects": [
                {
                    "id": project.id,
                    "title": project.title,
                    "description": project.description,
                    "difficulty": project.difficulty,
                    "requirements": project.requirements,
                    "scaffold_path": project.scaffold_path,
                    "solution_path": project.solution_path,
                    "test_file_path": project.test_file_path,
                    "estimated_hours": project.estimated_hours,
                    "tags": project.tags
                }
                for project in self.practice_projects
            ]
        }