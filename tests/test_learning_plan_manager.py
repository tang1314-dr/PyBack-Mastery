"""测试学习计划管理器"""

import pytest
import json
from pathlib import Path

from src.learning_plan_manager import LearningPlanManager
from src.models import LearningModule
from src.exceptions import LearningPlanError


@pytest.fixture
def valid_learning_plan_data(sample_modules):
    """创建有效的学习计划数据"""
    modules_data = []
    for module in sample_modules:
        module_dict = {
            "id": module.id,
            "title": module.title,
            "description": module.description,
            "order": module.order,
            "prerequisites": module.prerequisites,
            "learning_objectives": module.learning_objectives,
            "estimated_hours": module.estimated_hours,
            "topics": [
                {
                    "id": t.id,
                    "title": t.title,
                    "content": t.content,
                    "order": t.order
                }
                for t in module.topics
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
                for e in module.code_examples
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
                for p in module.practice_projects
            ]
        }
        modules_data.append(module_dict)
    
    return {"modules": modules_data}


@pytest.fixture
def valid_data_file(tmp_path, valid_learning_plan_data):
    """创建有效的数据文件"""
    data_file = tmp_path / "learning_plan.json"
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(valid_learning_plan_data, f, ensure_ascii=False, indent=2)
    return str(data_file)


@pytest.mark.unit
class TestLearningPlanManagerInit:
    """测试LearningPlanManager初始化"""
    
    def test_init_creates_empty_modules_dict(self, tmp_path):
        """测试初始化创建空的模块字典"""
        data_path = str(tmp_path / "test.json")
        manager = LearningPlanManager(data_path)
        
        assert manager.data_path == data_path
        assert isinstance(manager.modules, dict)
        assert len(manager.modules) == 0


@pytest.mark.unit
class TestLoadModules:
    """测试加载模块功能"""
    
    def test_load_modules_success(self, valid_data_file):
        """测试成功加载模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        assert len(manager.modules) == 2
        assert "module-01" in manager.modules
        assert "module-02" in manager.modules
    
    def test_load_modules_file_not_found(self, tmp_path):
        """测试文件不存在时抛出异常"""
        non_existent_file = str(tmp_path / "non_existent.json")
        manager = LearningPlanManager(non_existent_file)
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.load_modules()
        
        assert "未找到" in str(exc_info.value)
    
    def test_load_modules_invalid_json(self, tmp_path):
        """测试JSON格式错误时抛出异常"""
        invalid_file = tmp_path / "invalid.json"
        with open(invalid_file, 'w') as f:
            f.write("{ invalid json }")
        
        manager = LearningPlanManager(str(invalid_file))
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.load_modules()
        
        assert "格式错误" in str(exc_info.value)
    
    def test_load_modules_missing_required_fields(self, tmp_path):
        """测试缺少必需字段时抛出异常"""
        invalid_data = {
            "modules": [
                {
                    "id": "module-01",
                    # 缺少title, description等必需字段
                }
            ]
        }
        invalid_file = tmp_path / "invalid_data.json"
        with open(invalid_file, 'w', encoding='utf-8') as f:
            json.dump(invalid_data, f)
        
        manager = LearningPlanManager(str(invalid_file))
        
        with pytest.raises(LearningPlanError) as exc_info:
            manager.load_modules()
        
        assert "格式不正确" in str(exc_info.value)
    
    def test_load_modules_parses_all_components(self, valid_data_file):
        """测试加载模块时正确解析所有组件"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("module-01")
        assert module is not None
        assert module.id == "module-01"
        assert module.title == "Python Basics"
        assert len(module.code_examples) == 3
        assert len(module.practice_projects) == 1
        assert module.estimated_hours == 10
        assert len(module.learning_objectives) > 0


@pytest.mark.unit
class TestGetModule:
    """测试获取单个模块"""
    
    def test_get_module_exists(self, valid_data_file):
        """测试获取存在的模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("module-01")
        
        assert module is not None
        assert isinstance(module, LearningModule)
        assert module.id == "module-01"
        assert module.title == "Python Basics"
    
    def test_get_module_not_exists(self, valid_data_file):
        """测试获取不存在的模块返回None"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("non-existent-module")
        
        assert module is None
    
    def test_get_module_before_load(self, valid_data_file):
        """测试在加载前获取模块返回None"""
        manager = LearningPlanManager(valid_data_file)
        
        module = manager.get_module("module-01")
        
        assert module is None


@pytest.mark.unit
class TestGetAllModules:
    """测试获取所有模块"""
    
    def test_get_all_modules_returns_list(self, valid_data_file):
        """测试返回列表"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        modules = manager.get_all_modules()
        
        assert isinstance(modules, list)
        assert len(modules) == 2
    
    def test_get_all_modules_sorted_by_order(self, valid_data_file):
        """测试模块按order字段排序"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        modules = manager.get_all_modules()
        
        # 验证排序
        orders = [m.order for m in modules]
        assert orders == sorted(orders)
        assert modules[0].id == "module-01"
        assert modules[1].id == "module-02"
    
    def test_get_all_modules_empty(self, tmp_path):
        """测试空模块列表"""
        empty_data = {"modules": []}
        data_file = tmp_path / "empty.json"
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(empty_data, f)
        
        manager = LearningPlanManager(str(data_file))
        manager.load_modules()
        
        modules = manager.get_all_modules()
        
        assert isinstance(modules, list)
        assert len(modules) == 0


@pytest.mark.unit
class TestGetNextModule:
    """测试获取下一个模块"""
    
    def test_get_next_module_exists(self, valid_data_file):
        """测试获取存在的下一个模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        next_module = manager.get_next_module("module-01")
        
        assert next_module is not None
        assert next_module.id == "module-02"
    
    def test_get_next_module_last_module(self, valid_data_file):
        """测试最后一个模块没有下一个"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        next_module = manager.get_next_module("module-02")
        
        assert next_module is None
    
    def test_get_next_module_invalid_id(self, valid_data_file):
        """测试无效的模块ID"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        next_module = manager.get_next_module("non-existent")
        
        assert next_module is None


@pytest.mark.unit
class TestValidatePrerequisites:
    """测试前置依赖验证"""
    
    def test_validate_prerequisites_no_dependencies(self, valid_data_file):
        """测试没有前置依赖的模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        result = manager.validate_prerequisites("module-01", set())
        
        assert result is True
    
    def test_validate_prerequisites_all_satisfied(self, valid_data_file):
        """测试所有前置依赖都满足"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        completed = {"module-01"}
        result = manager.validate_prerequisites("module-02", completed)
        
        assert result is True
    
    def test_validate_prerequisites_not_satisfied(self, valid_data_file):
        """测试前置依赖未满足"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        completed = set()  # 没有完成任何模块
        result = manager.validate_prerequisites("module-02", completed)
        
        assert result is False
    
    def test_validate_prerequisites_partial_satisfied(self, tmp_path):
        """测试部分前置依赖满足"""
        # 创建一个有多个前置依赖的模块
        data = {
            "modules": [
                {
                    "id": "module-01",
                    "title": "模块1",
                    "description": "描述1",
                    "order": 1,
                    "prerequisites": [],
                    "learning_objectives": [],
                    "estimated_hours": 10
                },
                {
                    "id": "module-02",
                    "title": "模块2",
                    "description": "描述2",
                    "order": 2,
                    "prerequisites": [],
                    "learning_objectives": [],
                    "estimated_hours": 10
                },
                {
                    "id": "module-03",
                    "title": "模块3",
                    "description": "描述3",
                    "order": 3,
                    "prerequisites": ["module-01", "module-02"],
                    "learning_objectives": [],
                    "estimated_hours": 10
                }
            ]
        }
        data_file = tmp_path / "multi_prereq.json"
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        
        manager = LearningPlanManager(str(data_file))
        manager.load_modules()
        
        # 只完成了一个前置依赖
        completed = {"module-01"}
        result = manager.validate_prerequisites("module-03", completed)
        
        assert result is False
        
        # 完成所有前置依赖
        completed = {"module-01", "module-02"}
        result = manager.validate_prerequisites("module-03", completed)
        
        assert result is True
    
    def test_validate_prerequisites_invalid_module(self, valid_data_file):
        """测试无效的模块ID"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        result = manager.validate_prerequisites("non-existent", set())
        
        assert result is False


@pytest.mark.unit
class TestModuleContentIntegrity:
    """测试模块内容完整性"""
    
    def test_module_has_required_fields(self, valid_data_file):
        """测试模块包含必需字段"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("module-01")
        content = module.get_content()
        
        # 验证需求1.3：模块内容应包含学习目标、知识点列表和预计学习时间
        assert "learning_objectives" in content
        assert "topics" in content
        assert "estimated_hours" in content
        assert isinstance(content["learning_objectives"], list)
        assert isinstance(content["topics"], list)
        assert isinstance(content["estimated_hours"], int)
    
    def test_module_has_practice_projects(self, valid_data_file):
        """测试模块包含练习项目"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("module-01")
        
        # 验证需求1.4：每个模块应包含至少一个练习项目
        assert len(module.practice_projects) >= 1
    
    def test_module_has_code_examples(self, valid_data_file):
        """测试模块包含代码示例"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        module = manager.get_module("module-01")
        
        # 验证需求1.4：每个模块应包含至少一个代码示例
        assert len(module.code_examples) >= 1


@pytest.mark.unit
class TestCanAccessModule:
    """测试模块访问权限检查"""
    
    def test_can_access_module_no_prerequisites(self, valid_data_file):
        """测试访问没有前置依赖的模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        can_access, message = manager.can_access_module("module-01", set())
        
        assert can_access is True
        assert message is None
    
    def test_can_access_module_prerequisites_satisfied(self, valid_data_file):
        """测试前置依赖满足时可以访问"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        completed = {"module-01"}
        can_access, message = manager.can_access_module("module-02", completed)
        
        assert can_access is True
        assert message is None
    
    def test_can_access_module_prerequisites_not_satisfied(self, valid_data_file):
        """测试前置依赖未满足时不能访问"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        completed = set()
        can_access, message = manager.can_access_module("module-02", completed)
        
        assert can_access is False
        assert message is not None
        assert "需要先完成" in message
        assert "Python Basics" in message
    
    def test_can_access_module_invalid_id(self, valid_data_file):
        """测试访问不存在的模块"""
        manager = LearningPlanManager(valid_data_file)
        manager.load_modules()
        
        can_access, message = manager.can_access_module("non-existent", set())
        
        assert can_access is False
        assert message == "模块不存在"
    
    def test_can_access_module_multiple_prerequisites(self, tmp_path):
        """测试多个前置依赖的情况"""
        # 创建一个有多个前置依赖的模块
        data = {
            "modules": [
                {
                    "id": "module-01",
                    "title": "模块1",
                    "description": "描述1",
                    "order": 1,
                    "prerequisites": [],
                    "learning_objectives": [],
                    "estimated_hours": 10
                },
                {
                    "id": "module-02",
                    "title": "模块2",
                    "description": "描述2",
                    "order": 2,
                    "prerequisites": [],
                    "learning_objectives": [],
                    "estimated_hours": 10
                },
                {
                    "id": "module-03",
                    "title": "模块3",
                    "description": "描述3",
                    "order": 3,
                    "prerequisites": ["module-01", "module-02"],
                    "learning_objectives": [],
                    "estimated_hours": 10
                }
            ]
        }
        data_file = tmp_path / "multi_prereq.json"
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f)
        
        manager = LearningPlanManager(str(data_file))
        manager.load_modules()
        
        # 只完成了一个前置依赖
        completed = {"module-01"}
        can_access, message = manager.can_access_module("module-03", completed)
        
        assert can_access is False
        assert message is not None
        assert "需要先完成" in message
        assert "模块2" in message
        
        # 完成所有前置依赖
        completed = {"module-01", "module-02"}
        can_access, message = manager.can_access_module("module-03", completed)
        
        assert can_access is True
        assert message is None
