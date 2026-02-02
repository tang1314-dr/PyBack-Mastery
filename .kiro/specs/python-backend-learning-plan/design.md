# 设计文档：Python后端学习计划

## 概述

Python后端学习计划是一个教育性质的项目，旨在提供一套完整的、结构化的Python后端开发学习路径。该系统采用模块化设计，每个学习模块包含理论知识、代码示例和实践项目。学习者可以按照预定的学习路径逐步掌握后端开发的核心技能。

系统的核心设计理念是"边学边练"，通过实际编码来巩固理论知识。每个学习模块都配有可运行的代码示例和练习项目，学习者可以在本地环境中运行和修改这些代码，从而获得实践经验。

技术栈选择：
- **Web框架**: FastAPI（现代、高性能、自动生成API文档）
- **数据库**: SQLite（开发环境）和PostgreSQL（生产环境示例）
- **ORM**: SQLAlchemy（Python最流行的ORM框架）
- **测试框架**: pytest（功能强大、易于使用）
- **认证**: JWT（JSON Web Token）

## 架构

系统采用分层架构设计，主要包含以下几层：

### 1. 数据层（Data Layer）
- **学习计划数据**: 存储学习模块的元数据、内容结构
- **进度数据**: 存储学习者的学习进度
- **代码示例**: 存储可运行的示例代码文件

### 2. 业务逻辑层（Business Logic Layer）
- **学习计划管理器**: 管理学习模块的加载、排序和展示
- **进度跟踪器**: 管理学习进度的记录和查询
- **代码示例管理器**: 管理代码示例的加载和执行
- **练习项目管理器**: 管理练习项目的创建和验证

### 3. 展示层（Presentation Layer）
- **CLI界面**: 命令行交互界面，用于浏览学习计划和管理进度
- **Web界面（可选）**: 基于FastAPI的Web界面，提供更友好的交互体验

### 架构图

```mermaid
graph TB
    subgraph "展示层"
        CLI[CLI界面]
        WEB[Web界面]
    end
    
    subgraph "业务逻辑层"
        LPM[学习计划管理器]
        PT[进度跟踪器]
        CEM[代码示例管理器]
        PPM[练习项目管理器]
    end
    
    subgraph "数据层"
        LPD[(学习计划数据)]
        PD[(进度数据)]
        CE[(代码示例)]
    end
    
    CLI --> LPM
    CLI --> PT
    WEB --> LPM
    WEB --> PT
    
    LPM --> LPD
    PT --> PD
    CEM --> CE
    PPM --> CE
    
    LPM --> CEM
    LPM --> PPM
```

## 组件和接口

### 1. 学习模块（LearningModule）

学习模块是学习计划的基本单元，包含一个主题的完整学习内容。

```python
class LearningModule:
    """学习模块类"""
    
    def __init__(
        self,
        id: str,
        title: str,
        description: str,
        order: int,
        prerequisites: List[str],
        learning_objectives: List[str],
        estimated_hours: int
    ):
        self.id = id
        self.title = title
        self.description = description
        self.order = order
        self.prerequisites = prerequisites
        self.learning_objectives = learning_objectives
        self.estimated_hours = estimated_hours
        self.topics: List[Topic] = []
        self.code_examples: List[CodeExample] = []
        self.practice_projects: List[PracticeProject] = []
    
    def add_topic(self, topic: Topic) -> None:
        """添加知识点"""
        pass
    
    def add_code_example(self, example: CodeExample) -> None:
        """添加代码示例"""
        pass
    
    def add_practice_project(self, project: PracticeProject) -> None:
        """添加练习项目"""
        pass
    
    def get_content(self) -> Dict[str, Any]:
        """获取模块的完整内容"""
        pass
```

### 2. 学习计划管理器（LearningPlanManager）

负责管理所有学习模块，提供学习路径的查询和导航功能。

```python
class LearningPlanManager:
    """学习计划管理器"""
    
    def __init__(self, data_path: str):
        self.data_path = data_path
        self.modules: Dict[str, LearningModule] = {}
    
    def load_modules(self) -> None:
        """从数据文件加载所有学习模块"""
        pass
    
    def get_module(self, module_id: str) -> Optional[LearningModule]:
        """获取指定的学习模块"""
        pass
    
    def get_all_modules(self) -> List[LearningModule]:
        """获取所有学习模块，按顺序排列"""
        pass
    
    def get_next_module(self, current_module_id: str) -> Optional[LearningModule]:
        """获取下一个学习模块"""
        pass
    
    def validate_prerequisites(
        self, 
        module_id: str, 
        completed_modules: Set[str]
    ) -> bool:
        """验证是否满足前置要求"""
        pass
```

### 3. 进度跟踪器（ProgressTracker）

负责记录和管理学习者的学习进度。

```python
class ProgressTracker:
    """进度跟踪器"""
    
    def __init__(self, storage_path: str):
        self.storage_path = storage_path
        self.progress_data: Dict[str, ModuleProgress] = {}
    
    def load_progress(self) -> None:
        """从本地文件加载进度数据"""
        pass
    
    def save_progress(self) -> None:
        """保存进度数据到本地文件"""
        pass
    
    def mark_module_complete(self, module_id: str) -> None:
        """标记模块为已完成"""
        pass
    
    def mark_project_complete(self, module_id: str, project_id: str) -> None:
        """标记练习项目为已完成"""
        pass
    
    def get_module_progress(self, module_id: str) -> ModuleProgress:
        """获取指定模块的进度"""
        pass
    
    def get_overall_progress(self) -> float:
        """获取整体学习进度百分比"""
        pass
    
    def get_completed_modules(self) -> Set[str]:
        """获取已完成的模块ID集合"""
        pass
```

### 4. 代码示例管理器（CodeExampleManager）

负责管理和展示代码示例。

```python
class CodeExampleManager:
    """代码示例管理器"""
    
    def __init__(self, examples_path: str):
        self.examples_path = examples_path
    
    def get_example(self, module_id: str, example_id: str) -> CodeExample:
        """获取指定的代码示例"""
        pass
    
    def list_examples(self, module_id: str) -> List[CodeExample]:
        """列出模块的所有代码示例"""
        pass
    
    def run_example(self, example: CodeExample) -> ExecutionResult:
        """运行代码示例"""
        pass
    
    def validate_example(self, example: CodeExample) -> bool:
        """验证代码示例是否可以正常运行"""
        pass
```

### 5. 练习项目管理器（PracticeProjectManager）

负责管理练习项目的创建和验证。

```python
class PracticeProjectManager:
    """练习项目管理器"""
    
    def __init__(self, projects_path: str):
        self.projects_path = projects_path
    
    def get_project(self, module_id: str, project_id: str) -> PracticeProject:
        """获取指定的练习项目"""
        pass
    
    def create_project_scaffold(
        self, 
        project: PracticeProject, 
        target_path: str
    ) -> None:
        """创建练习项目的初始代码框架"""
        pass
    
    def get_reference_solution(
        self, 
        module_id: str, 
        project_id: str
    ) -> str:
        """获取练习项目的参考实现"""
        pass
    
    def validate_project(self, project_path: str) -> ValidationResult:
        """验证练习项目是否完成"""
        pass
```

## 数据模型

### 1. 学习模块数据结构

```python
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
    test_file_path: Optional[str]
    estimated_hours: int
```

### 2. 进度数据结构

```python
@dataclass
class ModuleProgress:
    """模块进度"""
    module_id: str
    status: str  # "not_started", "in_progress", "completed"
    completed_projects: Set[str]
    started_at: Optional[datetime]
    completed_at: Optional[datetime]
    
@dataclass
class LearningProgress:
    """整体学习进度"""
    learner_id: str
    modules: Dict[str, ModuleProgress]
    created_at: datetime
    updated_at: datetime
```

### 3. 执行结果数据结构

```python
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
```

### 数据存储格式

学习计划数据使用JSON格式存储，结构如下：

```json
{
  "modules": [
    {
      "id": "module-01-python-basics",
      "title": "Python基础",
      "description": "学习Python语言的基础语法和核心概念",
      "order": 1,
      "prerequisites": [],
      "learning_objectives": [
        "掌握Python基本语法",
        "理解数据类型和控制流",
        "学会使用函数和模块"
      ],
      "estimated_hours": 10,
      "topics": [...],
      "code_examples": [...],
      "practice_projects": [...]
    }
  ]
}
```

进度数据也使用JSON格式存储在本地文件：

```json
{
  "learner_id": "default",
  "modules": {
    "module-01-python-basics": {
      "module_id": "module-01-python-basics",
      "status": "completed",
      "completed_projects": ["project-01-hello-world"],
      "started_at": "2024-01-01T10:00:00",
      "completed_at": "2024-01-05T15:30:00"
    }
  },
  "created_at": "2024-01-01T10:00:00",
  "updated_at": "2024-01-05T15:30:00"
}
```


## 正确性属性

*属性是一个特征或行为，应该在系统的所有有效执行中保持为真——本质上是关于系统应该做什么的形式化陈述。属性作为人类可读规范和机器可验证的正确性保证之间的桥梁。*

### 属性 1: 模块排序一致性

*对于任意*学习模块集合，当获取所有模块时，返回的列表应当按照每个模块的order字段升序排列。

**验证需求: 1.2**

### 属性 2: 模块内容完整性

*对于任意*学习模块，当获取模块内容时，返回的数据应当包含学习目标（learning_objectives）、知识点列表（topics）和预计学习时间（estimated_hours）字段。

**验证需求: 1.3**

### 属性 3: 模块组件要求

*对于任意*学习模块，该模块应当包含至少一个练习项目（practice_projects列表非空）和至少一个代码示例（code_examples列表非空）。

**验证需求: 1.4**

### 属性 4: 依赖关系可见性

*对于任意*具有前置依赖的学习模块，当获取该模块信息时，返回的数据应当包含非空的prerequisites字段，明确列出所有前置模块ID。

**验证需求: 1.5**

### 属性 5: 练习项目信息完整性

*对于任意*练习项目，当获取项目信息时，返回的数据应当包含详细说明（description）、技术要求（requirements）、初始代码框架路径（scaffold_path）和参考实现路径（solution_path）。

**验证需求: 2.1, 2.2, 2.3**

### 属性 6: 练习项目技术点可见性

*对于任意*练习项目，当获取项目信息时，返回的数据应当包含该项目涉及的核心技术点（通过tags或requirements字段表示），且该字段非空。

**验证需求: 2.5**

### 属性 7: 代码示例数量要求

*对于任意*学习模块，该模块的代码示例列表（code_examples）长度应当至少为3。

**验证需求: 3.1**

### 属性 8: 代码示例说明完整性

*对于任意*代码示例，该示例应当包含非空的描述字段（description），提供代码的详细说明。

**验证需求: 3.2**

### 属性 9: 代码示例依赖声明

*对于任意*包含外部依赖的代码示例，该示例的dependencies字段应当非空，明确列出所有依赖项。

**验证需求: 3.4**

### 属性 10: 模块完成状态更新

*对于任意*模块ID，当调用mark_module_complete标记模块完成后，再次查询该模块的进度状态应当返回"completed"。

**验证需求: 4.1**

### 属性 11: 整体进度计算正确性

*对于任意*学习进度状态，整体进度百分比应当等于（已完成模块数量 / 总模块数量）× 100。

**验证需求: 4.2**

### 属性 12: 项目完成更新模块进度

*对于任意*模块ID和项目ID，当调用mark_project_complete标记项目完成后，查询该模块的进度应当在completed_projects集合中包含该项目ID。

**验证需求: 4.3**

### 属性 13: 进度数据持久化往返一致性

*对于任意*有效的学习进度对象，将其保存到文件然后重新加载，应当得到等价的进度对象（所有模块状态和完成项目集合保持一致）。

**验证需求: 4.4, 4.5**

### 属性 14: 前置依赖验证正确性

*对于任意*模块ID和已完成模块集合，当该模块的所有前置依赖都在已完成集合中时，validate_prerequisites应当返回True；否则返回False。

**验证需求: 1.5**

## 错误处理

### 1. 数据加载错误

**场景**: 学习计划数据文件不存在或格式错误

**处理策略**:
- 捕获文件读取异常（FileNotFoundError, JSONDecodeError）
- 记录详细错误日志
- 向用户显示友好的错误消息
- 提供数据文件修复建议

```python
def load_modules(self) -> None:
    try:
        with open(self.data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except FileNotFoundError:
        logger.error(f"学习计划数据文件不存在: {self.data_path}")
        raise LearningPlanError("学习计划数据文件未找到，请检查安装")
    except json.JSONDecodeError as e:
        logger.error(f"学习计划数据格式错误: {e}")
        raise LearningPlanError("学习计划数据格式错误，请重新安装")
```

### 2. 进度数据损坏

**场景**: 进度数据文件损坏或包含无效数据

**处理策略**:
- 尝试加载进度数据
- 如果失败，创建备份并初始化新的进度数据
- 通知用户进度数据已重置

```python
def load_progress(self) -> None:
    try:
        with open(self.storage_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.progress_data = self._parse_progress_data(data)
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        logger.warning(f"进度数据加载失败: {e}，将创建新的进度数据")
        if os.path.exists(self.storage_path):
            backup_path = f"{self.storage_path}.backup"
            shutil.copy(self.storage_path, backup_path)
            logger.info(f"已备份损坏的进度数据到: {backup_path}")
        self.progress_data = {}
```

### 3. 模块不存在

**场景**: 请求的模块ID不存在

**处理策略**:
- 返回None或抛出自定义异常
- 记录警告日志
- 向用户提供可用模块列表

```python
def get_module(self, module_id: str) -> Optional[LearningModule]:
    if module_id not in self.modules:
        logger.warning(f"请求的模块不存在: {module_id}")
        return None
    return self.modules[module_id]
```

### 4. 前置依赖未满足

**场景**: 学习者尝试访问未满足前置依赖的模块

**处理策略**:
- 验证前置依赖
- 如果未满足，显示清晰的错误消息
- 列出需要先完成的模块

```python
def can_access_module(
    self, 
    module_id: str, 
    completed_modules: Set[str]
) -> Tuple[bool, Optional[str]]:
    module = self.get_module(module_id)
    if not module:
        return False, "模块不存在"
    
    if not self.validate_prerequisites(module_id, completed_modules):
        missing = set(module.prerequisites) - completed_modules
        missing_titles = [self.modules[m].title for m in missing]
        return False, f"需要先完成以下模块: {', '.join(missing_titles)}"
    
    return True, None
```

### 5. 代码示例执行失败

**场景**: 代码示例运行时出错

**处理策略**:
- 捕获所有执行异常
- 返回详细的错误信息
- 提供调试建议

```python
def run_example(self, example: CodeExample) -> ExecutionResult:
    start_time = time.time()
    try:
        # 执行代码示例
        result = subprocess.run(
            ['python', example.file_path],
            capture_output=True,
            text=True,
            timeout=30
        )
        execution_time = time.time() - start_time
        
        if result.returncode == 0:
            return ExecutionResult(
                success=True,
                output=result.stdout,
                error=None,
                execution_time=execution_time
            )
        else:
            return ExecutionResult(
                success=False,
                output=result.stdout,
                error=result.stderr,
                execution_time=execution_time
            )
    except subprocess.TimeoutExpired:
        return ExecutionResult(
            success=False,
            output="",
            error="代码执行超时（超过30秒）",
            execution_time=30.0
        )
    except Exception as e:
        return ExecutionResult(
            success=False,
            output="",
            error=f"执行错误: {str(e)}",
            execution_time=time.time() - start_time
        )
```

### 6. 文件系统权限错误

**场景**: 无法写入进度数据或创建项目文件

**处理策略**:
- 捕获权限错误
- 提供清晰的错误消息
- 建议用户检查文件权限

```python
def save_progress(self) -> None:
    try:
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        with open(self.storage_path, 'w', encoding='utf-8') as f:
            json.dump(self._serialize_progress(), f, indent=2, ensure_ascii=False)
    except PermissionError:
        logger.error(f"没有权限写入进度文件: {self.storage_path}")
        raise LearningPlanError(
            f"无法保存学习进度，请检查文件权限: {self.storage_path}"
        )
    except OSError as e:
        logger.error(f"保存进度数据时发生错误: {e}")
        raise LearningPlanError(f"保存进度失败: {str(e)}")
```

## 测试策略

### 双重测试方法

本项目采用单元测试和基于属性的测试相结合的方法，以确保全面的代码覆盖和正确性验证。

**单元测试**:
- 验证特定示例和边缘情况
- 测试组件之间的集成点
- 测试错误条件和异常处理
- 验证特定模块是否包含必需的内容

**基于属性的测试**:
- 验证跨所有输入的通用属性
- 通过随机化实现全面的输入覆盖
- 测试数据结构的不变量
- 验证往返一致性（序列化/反序列化）

### 测试框架和工具

**主要测试框架**: pytest
- 功能强大、易于使用
- 丰富的插件生态系统
- 清晰的测试输出

**基于属性的测试库**: Hypothesis
- Python最流行的属性测试库
- 自动生成测试数据
- 智能缩减失败案例
- 与pytest无缝集成

**测试覆盖率工具**: pytest-cov
- 测量代码覆盖率
- 生成详细的覆盖率报告
- 识别未测试的代码路径

### 基于属性的测试配置

每个属性测试必须：
- 运行至少100次迭代（由于随机化）
- 使用注释标签引用设计文档中的属性
- 标签格式: `# Feature: python-backend-learning-plan, Property {number}: {property_text}`

示例：

```python
from hypothesis import given, strategies as st
import pytest

# Feature: python-backend-learning-plan, Property 1: 模块排序一致性
@given(st.lists(st.builds(LearningModule, ...)))
@pytest.mark.property_test
def test_modules_are_sorted_by_order(modules):
    """
    属性1: 对于任意学习模块集合，当获取所有模块时，
    返回的列表应当按照每个模块的order字段升序排列。
    """
    manager = LearningPlanManager(data_path="test_data.json")
    manager.modules = {m.id: m for m in modules}
    
    result = manager.get_all_modules()
    
    # 验证排序
    orders = [m.order for m in result]
    assert orders == sorted(orders)
```

### 测试组织结构

```
tests/
├── unit/
│   ├── test_learning_plan_manager.py
│   ├── test_progress_tracker.py
│   ├── test_code_example_manager.py
│   └── test_practice_project_manager.py
├── property/
│   ├── test_module_properties.py
│   ├── test_progress_properties.py
│   └── test_data_persistence_properties.py
├── integration/
│   ├── test_end_to_end_learning_flow.py
│   └── test_data_loading.py
└── conftest.py  # 共享的fixtures和配置
```

### 单元测试示例

```python
def test_mark_module_complete_updates_status():
    """测试标记模块完成功能"""
    tracker = ProgressTracker(storage_path="test_progress.json")
    module_id = "module-01-python-basics"
    
    tracker.mark_module_complete(module_id)
    
    progress = tracker.get_module_progress(module_id)
    assert progress.status == "completed"
    assert progress.completed_at is not None

def test_get_module_returns_none_for_invalid_id():
    """测试获取不存在的模块返回None"""
    manager = LearningPlanManager(data_path="test_data.json")
    
    result = manager.get_module("non-existent-module")
    
    assert result is None

def test_validate_prerequisites_with_missing_deps():
    """测试前置依赖验证 - 缺少依赖的情况"""
    manager = LearningPlanManager(data_path="test_data.json")
    # 设置测试数据：module-02依赖module-01
    completed = set()  # 没有完成任何模块
    
    result = manager.validate_prerequisites("module-02", completed)
    
    assert result is False
```

### 集成测试示例

```python
def test_complete_learning_flow():
    """测试完整的学习流程"""
    manager = LearningPlanManager(data_path="test_data.json")
    tracker = ProgressTracker(storage_path="test_progress.json")
    
    # 1. 获取第一个模块
    modules = manager.get_all_modules()
    first_module = modules[0]
    
    # 2. 完成第一个模块
    tracker.mark_module_complete(first_module.id)
    
    # 3. 验证进度更新
    progress = tracker.get_overall_progress()
    assert progress > 0
    
    # 4. 获取下一个模块
    next_module = manager.get_next_module(first_module.id)
    assert next_module is not None
    
    # 5. 验证可以访问下一个模块
    completed = tracker.get_completed_modules()
    can_access, msg = manager.can_access_module(next_module.id, completed)
    assert can_access is True
```

### 测试数据管理

使用pytest fixtures管理测试数据：

```python
@pytest.fixture
def sample_modules():
    """创建示例学习模块"""
    return [
        LearningModule(
            id="module-01",
            title="Python基础",
            description="学习Python基础",
            order=1,
            prerequisites=[],
            learning_objectives=["掌握基本语法"],
            estimated_hours=10
        ),
        LearningModule(
            id="module-02",
            title="Web框架",
            description="学习FastAPI",
            order=2,
            prerequisites=["module-01"],
            learning_objectives=["掌握FastAPI"],
            estimated_hours=15
        )
    ]

@pytest.fixture
def temp_progress_file(tmp_path):
    """创建临时进度文件"""
    progress_file = tmp_path / "progress.json"
    return str(progress_file)
```

### 持续集成

测试应当在每次代码提交时自动运行：

```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov hypothesis
      - name: Run tests
        run: |
          pytest tests/ --cov=src --cov-report=html --cov-report=term
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

### 测试覆盖率目标

- 整体代码覆盖率: 至少80%
- 核心业务逻辑: 至少90%
- 错误处理路径: 至少70%

### 性能测试考虑

虽然不是主要关注点，但应当注意：
- 大量模块加载的性能
- 进度数据序列化/反序列化的性能
- 确保测试运行时间合理（整个测试套件应在1分钟内完成）
