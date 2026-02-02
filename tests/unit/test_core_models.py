"""
Unit tests for core data models.

Tests the basic functionality of Topic, CodeExample, PracticeProject,
and LearningModule classes.
"""

import pytest
from src.models import Topic, CodeExample, PracticeProject, LearningModule


class TestTopic:
    """Test cases for the Topic class."""
    
    def test_topic_creation(self):
        """Test creating a topic with all required fields."""
        topic = Topic(
            id="topic-01",
            title="Python Variables",
            content="Learn about variables",
            order=1
        )
        
        assert topic.id == "topic-01"
        assert topic.title == "Python Variables"
        assert topic.content == "Learn about variables"
        assert topic.order == 1


class TestCodeExample:
    """Test cases for the CodeExample class."""
    
    def test_code_example_creation(self):
        """Test creating a code example with required fields."""
        example = CodeExample(
            id="example-01",
            title="Hello World",
            description="A simple hello world program",
            file_path="examples/hello.py"
        )
        
        assert example.id == "example-01"
        assert example.title == "Hello World"
        assert example.description == "A simple hello world program"
        assert example.file_path == "examples/hello.py"
        assert example.language == "python"  # default value
        assert example.dependencies == []  # default empty list
        assert example.tags == []  # default empty list
    
    def test_code_example_with_dependencies(self):
        """Test creating a code example with dependencies."""
        example = CodeExample(
            id="example-02",
            title="Web Request",
            description="Make HTTP requests",
            file_path="examples/requests.py",
            dependencies=["requests", "json"],
            tags=["web", "http"]
        )
        
        assert example.dependencies == ["requests", "json"]
        assert example.tags == ["web", "http"]


class TestPracticeProject:
    """Test cases for the PracticeProject class."""
    
    def test_practice_project_creation(self):
        """Test creating a practice project with required fields."""
        project = PracticeProject(
            id="project-01",
            title="Calculator",
            description="Build a calculator",
            difficulty="beginner"
        )
        
        assert project.id == "project-01"
        assert project.title == "Calculator"
        assert project.description == "Build a calculator"
        assert project.difficulty == "beginner"
        assert project.requirements == []  # default empty list
        assert project.estimated_hours == 1  # default value
        assert project.tags == []  # default empty list
    
    def test_practice_project_with_all_fields(self):
        """Test creating a practice project with all fields."""
        project = PracticeProject(
            id="project-02",
            title="Web Scraper",
            description="Build a web scraper",
            difficulty="intermediate",
            requirements=["Use requests library", "Parse HTML"],
            scaffold_path="projects/scraper/scaffold",
            solution_path="projects/scraper/solution",
            test_file_path="projects/scraper/test_scraper.py",
            estimated_hours=5,
            tags=["web", "scraping", "html"]
        )
        
        assert project.requirements == ["Use requests library", "Parse HTML"]
        assert project.scaffold_path == "projects/scraper/scaffold"
        assert project.solution_path == "projects/scraper/solution"
        assert project.test_file_path == "projects/scraper/test_scraper.py"
        assert project.estimated_hours == 5
        assert project.tags == ["web", "scraping", "html"]


class TestLearningModule:
    """Test cases for the LearningModule class."""
    
    def test_learning_module_creation(self):
        """Test creating a learning module with required fields."""
        module = LearningModule(
            id="module-01",
            title="Python Basics",
            description="Learn Python fundamentals",
            order=1
        )
        
        assert module.id == "module-01"
        assert module.title == "Python Basics"
        assert module.description == "Learn Python fundamentals"
        assert module.order == 1
        assert module.prerequisites == []  # default empty list
        assert module.learning_objectives == []  # default empty list
        assert module.estimated_hours == 1  # default value
        assert module.topics == []  # default empty list
        assert module.code_examples == []  # default empty list
        assert module.practice_projects == []  # default empty list
    
    def test_add_topic(self):
        """Test adding topics to a module."""
        module = LearningModule(
            id="module-01",
            title="Python Basics",
            description="Learn Python fundamentals",
            order=1
        )
        
        topic1 = Topic(id="topic-01", title="Variables", content="Learn variables", order=2)
        topic2 = Topic(id="topic-02", title="Data Types", content="Learn data types", order=1)
        
        module.add_topic(topic1)
        module.add_topic(topic2)
        
        assert len(module.topics) == 2
        # Topics should be sorted by order
        assert module.topics[0].order == 1
        assert module.topics[1].order == 2
        assert module.topics[0].title == "Data Types"
        assert module.topics[1].title == "Variables"
    
    def test_add_code_example(self):
        """Test adding code examples to a module."""
        module = LearningModule(
            id="module-01",
            title="Python Basics",
            description="Learn Python fundamentals",
            order=1
        )
        
        example = CodeExample(
            id="example-01",
            title="Hello World",
            description="A simple program",
            file_path="hello.py"
        )
        
        module.add_code_example(example)
        
        assert len(module.code_examples) == 1
        assert module.code_examples[0].id == "example-01"
    
    def test_add_practice_project(self):
        """Test adding practice projects to a module."""
        module = LearningModule(
            id="module-01",
            title="Python Basics",
            description="Learn Python fundamentals",
            order=1
        )
        
        project = PracticeProject(
            id="project-01",
            title="Calculator",
            description="Build a calculator",
            difficulty="beginner"
        )
        
        module.add_practice_project(project)
        
        assert len(module.practice_projects) == 1
        assert module.practice_projects[0].id == "project-01"
    
    def test_get_content(self):
        """Test getting complete module content."""
        module = LearningModule(
            id="module-01",
            title="Python Basics",
            description="Learn Python fundamentals",
            order=1,
            prerequisites=["module-00"],
            learning_objectives=["Learn variables", "Understand syntax"],
            estimated_hours=10
        )
        
        # Add a topic
        topic = Topic(id="topic-01", title="Variables", content="Learn variables", order=1)
        module.add_topic(topic)
        
        # Add a code example
        example = CodeExample(
            id="example-01",
            title="Hello World",
            description="A simple program",
            file_path="hello.py",
            dependencies=["os"],
            tags=["basic"]
        )
        module.add_code_example(example)
        
        # Add a practice project
        project = PracticeProject(
            id="project-01",
            title="Calculator",
            description="Build a calculator",
            difficulty="beginner",
            requirements=["Add function"],
            scaffold_path="scaffold/",
            solution_path="solution/",
            test_file_path="test.py",
            estimated_hours=2,
            tags=["math"]
        )
        module.add_practice_project(project)
        
        content = module.get_content()
        
        # Verify module metadata
        assert content["id"] == "module-01"
        assert content["title"] == "Python Basics"
        assert content["description"] == "Learn Python fundamentals"
        assert content["order"] == 1
        assert content["prerequisites"] == ["module-00"]
        assert content["learning_objectives"] == ["Learn variables", "Understand syntax"]
        assert content["estimated_hours"] == 10
        
        # Verify topics
        assert len(content["topics"]) == 1
        assert content["topics"][0]["id"] == "topic-01"
        assert content["topics"][0]["title"] == "Variables"
        
        # Verify code examples
        assert len(content["code_examples"]) == 1
        assert content["code_examples"][0]["id"] == "example-01"
        assert content["code_examples"][0]["dependencies"] == ["os"]
        assert content["code_examples"][0]["tags"] == ["basic"]
        
        # Verify practice projects
        assert len(content["practice_projects"]) == 1
        assert content["practice_projects"][0]["id"] == "project-01"
        assert content["practice_projects"][0]["requirements"] == ["Add function"]
        assert content["practice_projects"][0]["tags"] == ["math"]