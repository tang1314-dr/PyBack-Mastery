"""
Shared pytest fixtures and configuration for the test suite.

This module provides common test fixtures that can be used across
all test modules in the Python Backend Learning Plan system.
"""

import pytest
import tempfile
import json
import os
from pathlib import Path
from typing import List, Dict, Any
from datetime import datetime

from src.models import (
    LearningModule, Topic, CodeExample, PracticeProject,
    ModuleProgress, LearningProgress
)


@pytest.fixture
def sample_topic() -> Topic:
    """Create a sample topic for testing."""
    return Topic(
        id="topic-01",
        title="Python Variables",
        content="Learn about Python variables and data types",
        order=1
    )


@pytest.fixture
def sample_code_example() -> CodeExample:
    """Create a sample code example for testing."""
    return CodeExample(
        id="example-01",
        title="Hello World",
        description="A simple hello world program",
        file_path="examples/hello_world.py",
        language="python",
        dependencies=[],
        tags=["basic", "introduction"]
    )


@pytest.fixture
def sample_practice_project() -> PracticeProject:
    """Create a sample practice project for testing."""
    return PracticeProject(
        id="project-01",
        title="Calculator",
        description="Build a simple calculator",
        difficulty="beginner",
        requirements=["Implement basic arithmetic operations"],
        scaffold_path="projects/calculator/scaffold",
        solution_path="projects/calculator/solution",
        test_file_path="projects/calculator/test_calculator.py",
        estimated_hours=2,
        tags=["arithmetic", "functions"]
    )


@pytest.fixture
def sample_learning_module(
    sample_topic: Topic,
    sample_code_example: CodeExample,
    sample_practice_project: PracticeProject
) -> LearningModule:
    """Create a sample learning module for testing."""
    module = LearningModule(
        id="module-01",
        title="Python Basics",
        description="Learn Python fundamentals",
        order=1,
        prerequisites=[],
        learning_objectives=["Understand variables", "Learn basic syntax"],
        estimated_hours=10
    )
    module.add_topic(sample_topic)
    module.add_code_example(sample_code_example)
    module.add_practice_project(sample_practice_project)
    return module


@pytest.fixture
def sample_modules() -> List[LearningModule]:
    """Create a list of sample learning modules for testing."""
    modules = []
    
    # Module 1: Python Basics
    module1 = LearningModule(
        id="module-01",
        title="Python Basics",
        description="Learn Python fundamentals",
        order=1,
        prerequisites=[],
        learning_objectives=["Understand variables", "Learn basic syntax"],
        estimated_hours=10
    )
    
    # Add topics
    module1.add_topic(Topic(
        id="topic-01-01",
        title="Variables and Data Types",
        content="Learn about Python variables",
        order=1
    ))
    
    # Add code examples (at least 3 as per requirements)
    for i in range(3):
        module1.add_code_example(CodeExample(
            id=f"example-01-{i+1:02d}",
            title=f"Example {i+1}",
            description=f"Code example {i+1} for Python basics",
            file_path=f"examples/module01/example_{i+1:02d}.py",
            dependencies=[],
            tags=["basic"]
        ))
    
    # Add practice project
    module1.add_practice_project(PracticeProject(
        id="project-01-01",
        title="Hello World Project",
        description="Create your first Python program",
        difficulty="beginner",
        requirements=["Print hello world", "Use variables"],
        scaffold_path="projects/module01/hello_world/scaffold",
        solution_path="projects/module01/hello_world/solution",
        estimated_hours=1,
        tags=["introduction"]
    ))
    
    modules.append(module1)
    
    # Module 2: Control Flow (depends on Module 1)
    module2 = LearningModule(
        id="module-02",
        title="Control Flow",
        description="Learn about loops and conditionals",
        order=2,
        prerequisites=["module-01"],
        learning_objectives=["Master if statements", "Understand loops"],
        estimated_hours=8
    )
    
    # Add code examples (at least 3)
    for i in range(3):
        module2.add_code_example(CodeExample(
            id=f"example-02-{i+1:02d}",
            title=f"Control Flow Example {i+1}",
            description=f"Example demonstrating control flow concept {i+1}",
            file_path=f"examples/module02/example_{i+1:02d}.py",
            dependencies=[],
            tags=["control-flow"]
        ))
    
    # Add practice project
    module2.add_practice_project(PracticeProject(
        id="project-02-01",
        title="Number Guessing Game",
        description="Build a number guessing game using loops and conditionals",
        difficulty="beginner",
        requirements=["Use random numbers", "Implement game loop", "Handle user input"],
        scaffold_path="projects/module02/guessing_game/scaffold",
        solution_path="projects/module02/guessing_game/solution",
        estimated_hours=3,
        tags=["game", "loops", "conditionals"]
    ))
    
    modules.append(module2)
    
    return modules


@pytest.fixture
def sample_module_progress() -> ModuleProgress:
    """Create a sample module progress for testing."""
    progress = ModuleProgress(module_id="module-01")
    progress.mark_started()
    progress.add_completed_project("project-01-01")
    return progress


@pytest.fixture
def sample_learning_progress(sample_modules: List[LearningModule]) -> LearningProgress:
    """Create a sample learning progress for testing."""
    progress = LearningProgress(learner_id="test-learner")
    
    # Mark first module as completed
    progress.mark_module_complete("module-01")
    progress.mark_project_complete("module-01", "project-01-01")
    
    # Mark second module as in progress
    progress.mark_project_complete("module-02", "project-02-01")
    
    return progress


@pytest.fixture
def temp_json_file() -> str:
    """Create a temporary JSON file for testing."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_path = f.name
    
    yield temp_path
    
    # Cleanup
    if os.path.exists(temp_path):
        os.unlink(temp_path)


@pytest.fixture
def temp_progress_file() -> str:
    """Create a temporary progress file for testing."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        temp_path = f.name
    
    yield temp_path
    
    # Cleanup
    if os.path.exists(temp_path):
        os.unlink(temp_path)


@pytest.fixture
def sample_learning_plan_data(sample_modules: List[LearningModule]) -> Dict[str, Any]:
    """Create sample learning plan data in JSON format."""
    return {
        "modules": [
            {
                "id": module.id,
                "title": module.title,
                "description": module.description,
                "order": module.order,
                "prerequisites": module.prerequisites,
                "learning_objectives": module.learning_objectives,
                "estimated_hours": module.estimated_hours,
                "topics": [
                    {
                        "id": topic.id,
                        "title": topic.title,
                        "content": topic.content,
                        "order": topic.order
                    }
                    for topic in module.topics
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
                    for example in module.code_examples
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
                    for project in module.practice_projects
                ]
            }
            for module in sample_modules
        ]
    }


@pytest.fixture
def temp_learning_plan_file(
    temp_json_file: str,
    sample_learning_plan_data: Dict[str, Any]
) -> str:
    """Create a temporary learning plan JSON file with sample data."""
    with open(temp_json_file, 'w', encoding='utf-8') as f:
        json.dump(sample_learning_plan_data, f, indent=2, ensure_ascii=False)
    
    return temp_json_file