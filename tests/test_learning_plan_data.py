"""测试学习计划数据文件的完整性和正确性"""

import pytest
from src.learning_plan_manager import LearningPlanManager


class TestLearningPlanData:
    """测试学习计划数据文件"""
    
    @pytest.fixture
    def manager(self):
        """创建学习计划管理器实例"""
        manager = LearningPlanManager(data_path="data/learning_plan.json")
        manager.load_modules()
        return manager
    
    def test_has_five_core_modules(self, manager):
        """测试包含5个核心学习模块"""
        modules = manager.get_all_modules()
        assert len(modules) == 5, "应该包含5个核心学习模块"
    
    def test_module_01_python_basics(self, manager):
        """测试模块1: Python基础"""
        module = manager.get_module("module-01-python-basics")
        
        assert module is not None, "模块1应该存在"
        assert module.title == "Python基础"
        assert module.order == 1, "模块1的order应该是1"
        assert len(module.prerequisites) == 0, "模块1应该没有前置依赖"
        assert len(module.learning_objectives) > 0, "应该包含学习目标"
        assert module.estimated_hours > 0, "应该包含预计学习时间"
        assert len(module.topics) > 0, "应该包含知识点"
    
    def test_module_02_web_framework(self, manager):
        """测试模块2: Web框架"""
        module = manager.get_module("module-02-web-framework")
        
        assert module is not None, "模块2应该存在"
        assert module.title == "Web框架"
        assert module.order == 2, "模块2的order应该是2"
        assert "module-01-python-basics" in module.prerequisites, "模块2应该依赖模块1"
        assert len(module.learning_objectives) > 0, "应该包含学习目标"
        assert module.estimated_hours > 0, "应该包含预计学习时间"
        assert len(module.topics) > 0, "应该包含知识点"
    
    def test_module_03_database(self, manager):
        """测试模块3: 数据库操作"""
        module = manager.get_module("module-03-database")
        
        assert module is not None, "模块3应该存在"
        assert module.title == "数据库操作"
        assert module.order == 3, "模块3的order应该是3"
        assert "module-01-python-basics" in module.prerequisites, "模块3应该依赖模块1"
        assert len(module.learning_objectives) > 0, "应该包含学习目标"
        assert module.estimated_hours > 0, "应该包含预计学习时间"
        assert len(module.topics) > 0, "应该包含知识点"
    
    def test_module_04_api_design(self, manager):
        """测试模块4: API设计"""
        module = manager.get_module("module-04-api-design")
        
        assert module is not None, "模块4应该存在"
        assert module.title == "API设计"
        assert module.order == 4, "模块4的order应该是4"
        assert "module-02-web-framework" in module.prerequisites, "模块4应该依赖模块2"
        assert "module-03-database" in module.prerequisites, "模块4应该依赖模块3"
        assert len(module.learning_objectives) > 0, "应该包含学习目标"
        assert module.estimated_hours > 0, "应该包含预计学习时间"
        assert len(module.topics) > 0, "应该包含知识点"
    
    def test_module_05_authentication(self, manager):
        """测试模块5: 认证授权"""
        module = manager.get_module("module-05-authentication")
        
        assert module is not None, "模块5应该存在"
        assert module.title == "认证授权"
        assert module.order == 5, "模块5的order应该是5"
        assert "module-04-api-design" in module.prerequisites, "模块5应该依赖模块4"
        assert len(module.learning_objectives) > 0, "应该包含学习目标"
        assert module.estimated_hours > 0, "应该包含预计学习时间"
        assert len(module.topics) > 0, "应该包含知识点"
    
    def test_all_modules_have_required_fields(self, manager):
        """测试所有模块都包含必需的字段"""
        modules = manager.get_all_modules()
        
        for module in modules:
            # 验证需求 1.3: 模块应包含学习目标、知识点列表和预计学习时间
            assert len(module.learning_objectives) > 0, f"模块 {module.id} 应该包含学习目标"
            assert len(module.topics) > 0, f"模块 {module.id} 应该包含知识点列表"
            assert module.estimated_hours > 0, f"模块 {module.id} 应该包含预计学习时间"
            
            # 验证需求 1.4: 每个模块应包含至少一个练习项目
            assert len(module.practice_projects) >= 1, f"模块 {module.id} 应该包含至少一个练习项目"
            
            # 验证需求 3.1: 每个模块应包含至少3个代码示例
            assert len(module.code_examples) >= 3, f"模块 {module.id} 应该包含至少3个代码示例"
    
    def test_modules_are_sorted_by_order(self, manager):
        """测试模块按order字段排序 - 验证需求 1.2"""
        modules = manager.get_all_modules()
        
        orders = [m.order for m in modules]
        assert orders == sorted(orders), "模块应该按order字段升序排列"
        assert orders == [1, 2, 3, 4, 5], "模块的order应该是1, 2, 3, 4, 5"
    
    def test_dependency_chain_is_valid(self, manager):
        """测试依赖链是有效的 - 验证需求 1.5"""
        # 模块1没有依赖
        assert manager.validate_prerequisites("module-01-python-basics", set())
        
        # 模块2依赖模块1
        assert not manager.validate_prerequisites("module-02-web-framework", set())
        assert manager.validate_prerequisites("module-02-web-framework", {"module-01-python-basics"})
        
        # 模块3依赖模块1
        assert not manager.validate_prerequisites("module-03-database", set())
        assert manager.validate_prerequisites("module-03-database", {"module-01-python-basics"})
        
        # 模块4依赖模块2和3
        assert not manager.validate_prerequisites("module-04-api-design", {"module-02-web-framework"})
        assert not manager.validate_prerequisites("module-04-api-design", {"module-03-database"})
        assert manager.validate_prerequisites("module-04-api-design", {"module-02-web-framework", "module-03-database"})
        
        # 模块5依赖模块4
        assert not manager.validate_prerequisites("module-05-authentication", set())
        assert manager.validate_prerequisites("module-05-authentication", {"module-04-api-design"})
    
    def test_code_examples_have_required_fields(self, manager):
        """测试代码示例包含必需的字段"""
        modules = manager.get_all_modules()
        
        for module in modules:
            for example in module.code_examples:
                # 验证需求 3.2: 代码示例应包含详细注释和说明
                assert example.description, f"代码示例 {example.id} 应该包含描述"
                assert len(example.description) > 0, f"代码示例 {example.id} 的描述不应为空"
                
                # 验证基本字段
                assert example.title, f"代码示例 {example.id} 应该包含标题"
                assert example.file_path, f"代码示例 {example.id} 应该包含文件路径"
                assert example.language, f"代码示例 {example.id} 应该包含语言"
    
    def test_practice_projects_have_required_fields(self, manager):
        """测试练习项目包含必需的字段"""
        modules = manager.get_all_modules()
        
        for module in modules:
            for project in module.practice_projects:
                # 验证需求 2.1, 2.2, 2.3: 项目应包含详细说明、技术要求和预期成果
                assert project.description, f"练习项目 {project.id} 应该包含描述"
                assert len(project.requirements) > 0, f"练习项目 {project.id} 应该包含技术要求"
                assert project.scaffold_path, f"练习项目 {project.id} 应该包含初始代码框架路径"
                assert project.solution_path, f"练习项目 {project.id} 应该包含参考实现路径"
                
                # 验证需求 2.5: 项目应显示涉及的核心技术点
                assert len(project.tags) > 0, f"练习项目 {project.id} 应该包含技术标签"
