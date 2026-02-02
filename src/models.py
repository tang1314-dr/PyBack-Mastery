"""核心数据模型"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Set, Optional, Any


@dataclass
class Topic:
    """知识点"""
    id: str
    title: str
    content: str
    order: int


@dataclass
class CodeExample:
    """代码示例"""
    id: str
    title: str
    description: str
    file_path: str
    language: str
    dependencies: List[str]
    tags: List[str]


@dataclass
class PracticeProject:
    """练习项目"""
    id: str
    title: str
    description: str
    difficulty: str  # "beginner", "intermediate", "advanced"
    requirements: List[str]
    scaffold_path: str
    solution_path: str
    test_file_path: Optional[str] = None
    estimated_hours: int = 0
    tags: List[str] = field(default_factory=list)


@dataclass
class LearningModule:
    """学习模块类"""
    id: str
    title: str
    description: str
    order: int
    prerequisites: List[str]
    learning_objectives: List[str]
    estimated_hours: int
    topics: List[Topic] = field(default_factory=list)
    code_examples: List[CodeExample] = field(default_factory=list)
    practice_projects: List[PracticeProject] = field(default_factory=list)
    
    def add_topic(self, topic: Topic) -> None:
        """添加知识点"""
        self.topics.append(topic)
    
    def add_code_example(self, example: CodeExample) -> None:
        """添加代码示例"""
        self.code_examples.append(example)
    
    def add_practice_project(self, project: PracticeProject) -> None:
        """添加练习项目"""
        self.practice_projects.append(project)
    
    def get_content(self) -> Dict[str, Any]:
        """获取模块的完整内容"""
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
                    "id": t.id,
                    "title": t.title,
                    "content": t.content,
                    "order": t.order
                }
                for t in self.topics
            ],
            "code_examples": [
                {
                    "id": e.id,
                    "title": e.title,
                    "description": e.description,
                    "file_path": e.file_path,
                    "language": e.language,
                    "dependencies": e.dependencies,
                    "tags": e.tags
                }
                for e in self.code_examples
            ],
            "practice_projects": [
                {
                    "id": p.id,
                    "title": p.title,
                    "description": p.description,
                    "difficulty": p.difficulty,
                    "requirements": p.requirements,
                    "scaffold_path": p.scaffold_path,
                    "solution_path": p.solution_path,
                    "test_file_path": p.test_file_path,
                    "estimated_hours": p.estimated_hours,
                    "tags": p.tags
                }
                for p in self.practice_projects
            ]
        }


@dataclass
class ModuleProgress:
    """模块进度"""
    module_id: str
    status: str  # "not_started", "in_progress", "completed"
    completed_projects: Set[str] = field(default_factory=set)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None


@dataclass
class LearningProgress:
    """整体学习进度"""
    learner_id: str
    modules: Dict[str, ModuleProgress] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)


@dataclass
class ExecutionResult:
    """代码执行结果"""
    success: bool
    output: str
    error: Optional[str]
    execution_time: float


@dataclass
class ValidationResult:
    """项目验证结果"""
    is_valid: bool
    passed_tests: int
    total_tests: int
    errors: List[str]
    suggestions: List[str]
