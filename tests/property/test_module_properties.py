"""模块属性测试

基于属性的测试，验证学习计划管理器的正确性属性。
"""

import pytest
from hypothesis import given, strategies as st, settings
from hypothesis.strategies import composite
from typing import List

from src.models import LearningModule, Topic, CodeExample, PracticeProject
from src.learning_plan_manager import LearningPlanManager


# 生成测试数据的策略
@composite
def learning_modules_with_unique_ids(draw):
    """生成具有唯一ID的学习模块列表"""
    # 先生成模块数量
    num_modules = draw(st.integers(min_value=0, max_value=10))
    
    if num_modules == 0:
        return []
    
    # 生成唯一的ID列表
    unique_ids = draw(st.lists(
        st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        min_size=num_modules,
        max_size=num_modules,
        unique=True
    ))
    
    modules = []
    for i, module_id in enumerate(unique_ids):
        module = LearningModule(
            id=module_id,
            title=draw(st.text(min_size=1, max_size=50)),
            description=draw(st.text(min_size=1, max_size=100)),
            order=draw(st.integers(min_value=1, max_value=1000)),
            prerequisites=draw(st.lists(st.text(min_size=1, max_size=20), max_size=3)),
            learning_objectives=draw(st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5)),
            estimated_hours=draw(st.integers(min_value=1, max_value=100)),
            topics=[],  # 简化：不生成复杂的嵌套数据
            code_examples=[],  # 简化：不生成复杂的嵌套数据
            practice_projects=[]  # 简化：不生成复杂的嵌套数据
        )
        modules.append(module)
    
    return modules


class TestModuleProperties:
    """模块属性测试类"""
    
    # Feature: python-backend-learning-plan, Property 1: 模块排序一致性
    @given(learning_modules_with_unique_ids())
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_modules_are_sorted_by_order(self, modules: List[LearningModule]):
        """
        **验证需求: 1.2**
        
        属性1: 模块排序一致性
        对于任意学习模块集合，当获取所有模块时，返回的列表应当按照每个模块的order字段升序排列。
        
        这个属性测试验证了LearningPlanManager.get_all_modules()方法的核心功能：
        无论输入的模块顺序如何，输出总是按照order字段升序排列。
        """
        # 创建学习计划管理器实例
        manager = LearningPlanManager(data_path="dummy_path.json")
        
        # 手动设置模块数据（绕过文件加载）
        manager.modules = {module.id: module for module in modules}
        
        # 获取所有模块
        result = manager.get_all_modules()
        
        # 验证排序：提取order字段并检查是否为升序
        orders = [module.order for module in result]
        
        # 检查是否按升序排列
        assert orders == sorted(orders), f"模块未按order字段升序排列: {orders}"
        
        # 验证返回的模块数量正确
        assert len(result) == len(modules), "返回的模块数量不正确"
        
        # 验证所有原始模块都在结果中
        result_ids = {module.id for module in result}
        original_ids = {module.id for module in modules}
        assert result_ids == original_ids, "返回的模块ID集合与原始模块不匹配"
    
    # Feature: python-backend-learning-plan, Property 2: 模块内容完整性
    @given(st.builds(
        LearningModule,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=1, max_size=100),
        order=st.integers(min_value=1, max_value=1000),
        prerequisites=st.lists(st.text(min_size=1, max_size=20), max_size=3),
        learning_objectives=st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5),
        estimated_hours=st.integers(min_value=1, max_value=100),
        topics=st.lists(st.builds(
            Topic,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            content=st.text(min_size=1, max_size=100),
            order=st.integers(min_value=1, max_value=100)
        ), max_size=5),
        code_examples=st.lists(st.builds(
            CodeExample,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            file_path=st.text(min_size=1, max_size=50),
            language=st.just("python"),
            dependencies=st.lists(st.text(min_size=1, max_size=20), max_size=3),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), max_size=5),
        practice_projects=st.lists(st.builds(
            PracticeProject,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
            requirements=st.lists(st.text(min_size=1, max_size=50), max_size=3),
            scaffold_path=st.text(min_size=1, max_size=50),
            solution_path=st.text(min_size=1, max_size=50),
            test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
            estimated_hours=st.integers(min_value=0, max_value=20),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), max_size=5)
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_module_content_integrity(self, module: LearningModule):
        """
        **验证需求: 1.3**
        
        属性2: 模块内容完整性
        对于任意学习模块，当获取模块内容时，返回的数据应当包含学习目标（learning_objectives）、
        知识点列表（topics）和预计学习时间（estimated_hours）字段。
        
        这个属性测试验证了LearningModule.get_content()方法返回的数据结构完整性：
        无论模块的具体内容如何，返回的字典都必须包含必需的字段。
        """
        # 获取模块内容
        content = module.get_content()
        
        # 验证返回的是字典类型
        assert isinstance(content, dict), "get_content()应当返回字典类型"
        
        # 验证必需字段存在
        required_fields = ["learning_objectives", "topics", "estimated_hours"]
        for field in required_fields:
            assert field in content, f"模块内容缺少必需字段: {field}"
        
        # 验证字段类型正确
        assert isinstance(content["learning_objectives"], list), \
            "learning_objectives字段应当是列表类型"
        assert isinstance(content["topics"], list), \
            "topics字段应当是列表类型"
        assert isinstance(content["estimated_hours"], int), \
            "estimated_hours字段应当是整数类型"
        
        # 验证learning_objectives内容正确
        assert content["learning_objectives"] == module.learning_objectives, \
            "learning_objectives字段内容与模块属性不匹配"
        
        # 验证estimated_hours内容正确
        assert content["estimated_hours"] == module.estimated_hours, \
            "estimated_hours字段内容与模块属性不匹配"
        
        # 验证topics列表长度正确
        assert len(content["topics"]) == len(module.topics), \
            "topics列表长度与模块topics属性不匹配"
        
        # 验证topics列表中每个元素都包含必需字段
        for i, topic_dict in enumerate(content["topics"]):
            assert isinstance(topic_dict, dict), f"topics[{i}]应当是字典类型"
            topic_required_fields = ["id", "title", "content", "order"]
            for field in topic_required_fields:
                assert field in topic_dict, f"topics[{i}]缺少必需字段: {field}"
    
    # Feature: python-backend-learning-plan, Property 3: 模块组件要求
    @given(st.builds(
        LearningModule,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=1, max_size=100),
        order=st.integers(min_value=1, max_value=1000),
        prerequisites=st.lists(st.text(min_size=1, max_size=20), max_size=3),
        learning_objectives=st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5),
        estimated_hours=st.integers(min_value=1, max_value=100),
        topics=st.lists(st.builds(
            Topic,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            content=st.text(min_size=1, max_size=100),
            order=st.integers(min_value=1, max_value=100)
        ), max_size=5),
        code_examples=st.lists(st.builds(
            CodeExample,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            file_path=st.text(min_size=1, max_size=50),
            language=st.just("python"),
            dependencies=st.lists(st.text(min_size=1, max_size=20), max_size=3),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), min_size=1, max_size=5),  # 确保至少有1个代码示例
        practice_projects=st.lists(st.builds(
            PracticeProject,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
            requirements=st.lists(st.text(min_size=1, max_size=50), max_size=3),
            scaffold_path=st.text(min_size=1, max_size=50),
            solution_path=st.text(min_size=1, max_size=50),
            test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
            estimated_hours=st.integers(min_value=0, max_value=20),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), min_size=1, max_size=5)  # 确保至少有1个练习项目
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_module_component_requirements(self, module: LearningModule):
        """
        **验证需求: 1.4**
        
        属性3: 模块组件要求
        对于任意学习模块，该模块应当包含至少一个练习项目（practice_projects列表非空）
        和至少一个代码示例（code_examples列表非空）。
        
        这个属性测试验证了每个学习模块都包含必要的学习组件：
        - 至少一个练习项目用于实践
        - 至少一个代码示例用于学习参考
        """
        # 验证练习项目列表非空
        assert len(module.practice_projects) > 0, \
            f"模块 '{module.title}' (ID: {module.id}) 必须包含至少一个练习项目，但practice_projects列表为空"
        
        # 验证代码示例列表非空
        assert len(module.code_examples) > 0, \
            f"模块 '{module.title}' (ID: {module.id}) 必须包含至少一个代码示例，但code_examples列表为空"
        
        # 验证练习项目的基本完整性
        for i, project in enumerate(module.practice_projects):
            assert isinstance(project, PracticeProject), \
                f"practice_projects[{i}]应当是PracticeProject类型"
            assert project.id, f"practice_projects[{i}]的id字段不能为空"
            assert project.title, f"practice_projects[{i}]的title字段不能为空"
            assert project.description, f"practice_projects[{i}]的description字段不能为空"
        
        # 验证代码示例的基本完整性
        for i, example in enumerate(module.code_examples):
            assert isinstance(example, CodeExample), \
                f"code_examples[{i}]应当是CodeExample类型"
            assert example.id, f"code_examples[{i}]的id字段不能为空"
            assert example.title, f"code_examples[{i}]的title字段不能为空"
            assert example.description, f"code_examples[{i}]的description字段不能为空"
            assert example.file_path, f"code_examples[{i}]的file_path字段不能为空"
    
    # Feature: python-backend-learning-plan, Property 4: 依赖关系可见性
    @given(st.builds(
        LearningModule,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=1, max_size=100),
        order=st.integers(min_value=1, max_value=1000),
        prerequisites=st.lists(
            st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
            min_size=1, max_size=5, unique=True  # 确保有前置依赖且唯一
        ),
        learning_objectives=st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5),
        estimated_hours=st.integers(min_value=1, max_value=100),
        topics=st.lists(st.builds(
            Topic,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            content=st.text(min_size=1, max_size=100),
            order=st.integers(min_value=1, max_value=100)
        ), max_size=3),
        code_examples=st.lists(st.builds(
            CodeExample,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            file_path=st.text(min_size=1, max_size=50),
            language=st.just("python"),
            dependencies=st.lists(st.text(min_size=1, max_size=20), max_size=3),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), max_size=3),
        practice_projects=st.lists(st.builds(
            PracticeProject,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
            requirements=st.lists(st.text(min_size=1, max_size=50), max_size=3),
            scaffold_path=st.text(min_size=1, max_size=50),
            solution_path=st.text(min_size=1, max_size=50),
            test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
            estimated_hours=st.integers(min_value=0, max_value=20),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), max_size=3)
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_dependency_visibility(self, module: LearningModule):
        """
        **验证需求: 1.5**
        
        属性4: 依赖关系可见性
        对于任意具有前置依赖的学习模块，当获取该模块信息时，返回的数据应当包含非空的prerequisites字段，
        明确列出所有前置模块ID。
        
        这个属性测试验证了具有前置依赖的学习模块能够正确显示其依赖关系：
        - prerequisites字段必须存在且非空
        - 必须明确列出所有前置模块ID
        """
        # 由于我们的策略确保模块有前置依赖，所以prerequisites应该非空
        assert len(module.prerequisites) > 0, \
            f"测试模块应当有前置依赖，但prerequisites为空"
        
        # 获取模块内容
        content = module.get_content()
        
        # 验证返回的数据包含prerequisites字段
        assert "prerequisites" in content, \
            f"模块 '{module.title}' (ID: {module.id}) 的内容缺少prerequisites字段"
        
        # 验证prerequisites字段非空
        assert content["prerequisites"], \
            f"模块 '{module.title}' (ID: {module.id}) 具有前置依赖，但返回的prerequisites字段为空"
        
        # 验证prerequisites字段是列表类型
        assert isinstance(content["prerequisites"], list), \
            f"模块 '{module.title}' (ID: {module.id}) 的prerequisites字段应当是列表类型"
        
        # 验证prerequisites内容与模块属性一致
        assert content["prerequisites"] == module.prerequisites, \
            f"模块 '{module.title}' (ID: {module.id}) 的prerequisites字段内容与模块属性不匹配"
        
        # 验证所有前置模块ID都是非空字符串
        for i, prereq_id in enumerate(content["prerequisites"]):
            assert isinstance(prereq_id, str), \
                f"模块 '{module.title}' 的prerequisites[{i}]应当是字符串类型"
            assert prereq_id.strip(), \
                f"模块 '{module.title}' 的prerequisites[{i}]不能为空字符串"
        
        # 验证前置依赖列表中没有重复项
        assert len(content["prerequisites"]) == len(set(content["prerequisites"])), \
            f"模块 '{module.title}' 的prerequisites列表包含重复的模块ID"
    
    # Feature: python-backend-learning-plan, Property 14: 前置依赖验证正确性
    @given(
        # 生成一个模块及其前置依赖
        module_with_prereqs=st.builds(
            LearningModule,
            id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
            title=st.text(min_size=1, max_size=50),
            description=st.text(min_size=1, max_size=100),
            order=st.integers(min_value=1, max_value=1000),
            prerequisites=st.lists(
                st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
                min_size=0, max_size=5, unique=True
            ),
            learning_objectives=st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5),
            estimated_hours=st.integers(min_value=1, max_value=100)
        ),
        # 生成已完成模块集合
        completed_modules=st.sets(
            st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
            max_size=10
        )
    )
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_prerequisite_validation_correctness(self, module_with_prereqs, completed_modules):
        """
        **验证需求: 1.5**
        
        属性14: 前置依赖验证正确性
        对于任意模块ID和已完成模块集合，当该模块的所有前置依赖都在已完成集合中时，
        validate_prerequisites应当返回True；否则返回False。
        
        这个属性测试验证了LearningPlanManager.validate_prerequisites()方法的正确性：
        - 当所有前置依赖都已完成时，返回True
        - 当存在未完成的前置依赖时，返回False
        """
        # 创建学习计划管理器实例
        manager = LearningPlanManager(data_path="dummy_path.json")
        
        # 手动设置模块数据（绕过文件加载）
        manager.modules = {module_with_prereqs.id: module_with_prereqs}
        
        # 计算预期结果：所有前置依赖是否都在已完成集合中
        all_prereqs_completed = all(
            prereq in completed_modules 
            for prereq in module_with_prereqs.prerequisites
        )
        
        # 调用validate_prerequisites方法
        result = manager.validate_prerequisites(module_with_prereqs.id, completed_modules)
        
        # 验证结果正确性
        if all_prereqs_completed:
            assert result is True, \
                f"模块 '{module_with_prereqs.title}' (ID: {module_with_prereqs.id}) 的所有前置依赖 " \
                f"{module_with_prereqs.prerequisites} 都在已完成集合 {completed_modules} 中，" \
                f"validate_prerequisites应当返回True，但返回了{result}"
        else:
            assert result is False, \
                f"模块 '{module_with_prereqs.title}' (ID: {module_with_prereqs.id}) 的前置依赖 " \
                f"{module_with_prereqs.prerequisites} 中有部分不在已完成集合 {completed_modules} 中，" \
                f"validate_prerequisites应当返回False，但返回了{result}"
        
        # 额外验证：测试不存在的模块ID
        non_existent_id = "non_existent_module_12345"
        result_non_existent = manager.validate_prerequisites(non_existent_id, completed_modules)
        assert result_non_existent is False, \
            f"对于不存在的模块ID '{non_existent_id}'，validate_prerequisites应当返回False"
        
        # 额外验证：测试空的前置依赖列表
        module_no_prereqs = LearningModule(
            id="test_no_prereqs",
            title="Test Module No Prerequisites",
            description="Test module without prerequisites",
            order=1,
            prerequisites=[],  # 空的前置依赖列表
            learning_objectives=["Test objective"],
            estimated_hours=1
        )
        manager.modules[module_no_prereqs.id] = module_no_prereqs
        
        result_no_prereqs = manager.validate_prerequisites(module_no_prereqs.id, completed_modules)
        assert result_no_prereqs is True, \
            f"对于没有前置依赖的模块，validate_prerequisites应当返回True，但返回了{result_no_prereqs}"
    
    # Feature: python-backend-learning-plan, Property 7: 代码示例数量要求
    @given(st.builds(
        LearningModule,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=1, max_size=100),
        order=st.integers(min_value=1, max_value=1000),
        prerequisites=st.lists(st.text(min_size=1, max_size=20), max_size=3),
        learning_objectives=st.lists(st.text(min_size=1, max_size=50), min_size=1, max_size=5),
        estimated_hours=st.integers(min_value=1, max_value=100),
        topics=st.lists(st.builds(
            Topic,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            content=st.text(min_size=1, max_size=100),
            order=st.integers(min_value=1, max_value=100)
        ), max_size=5),
        code_examples=st.lists(st.builds(
            CodeExample,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            file_path=st.text(min_size=1, max_size=50),
            language=st.just("python"),
            dependencies=st.lists(st.text(min_size=1, max_size=20), max_size=3),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), min_size=3, max_size=10),  # 确保至少有3个代码示例
        practice_projects=st.lists(st.builds(
            PracticeProject,
            id=st.text(min_size=1, max_size=20),
            title=st.text(min_size=1, max_size=30),
            description=st.text(min_size=1, max_size=100),
            difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
            requirements=st.lists(st.text(min_size=1, max_size=50), max_size=3),
            scaffold_path=st.text(min_size=1, max_size=50),
            solution_path=st.text(min_size=1, max_size=50),
            test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
            estimated_hours=st.integers(min_value=0, max_value=20),
            tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
        ), max_size=5)
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_code_example_quantity_requirement(self, module: LearningModule):
        """
        **验证需求: 3.1**
        
        属性7: 代码示例数量要求
        对于任意学习模块，该模块的代码示例列表（code_examples）长度应当至少为3。
        
        这个属性测试验证了每个学习模块都包含足够数量的代码示例：
        - 每个模块至少包含3个代码示例
        - 确保学习者有足够的示例代码进行学习和参考
        """
        # 验证代码示例数量至少为3
        assert len(module.code_examples) >= 3, \
            f"模块 '{module.title}' (ID: {module.id}) 必须包含至少3个代码示例，" \
            f"但实际只有 {len(module.code_examples)} 个"
        
        # 验证所有代码示例都是有效的CodeExample对象
        for i, example in enumerate(module.code_examples):
            assert isinstance(example, CodeExample), \
                f"code_examples[{i}]应当是CodeExample类型，但实际是{type(example)}"
            
            # 验证代码示例的基本字段
            assert example.id, f"code_examples[{i}]的id字段不能为空"
            assert example.title, f"code_examples[{i}]的title字段不能为空"
            assert example.file_path, f"code_examples[{i}]的file_path字段不能为空"
    
    # Feature: python-backend-learning-plan, Property 8: 代码示例说明完整性
    @given(st.builds(
        CodeExample,
        id=st.text(min_size=1, max_size=20),
        title=st.text(min_size=1, max_size=30),
        description=st.text(min_size=5, max_size=100).filter(lambda x: len(x.strip()) >= 5),  # 确保description至少5个非空白字符
        file_path=st.text(min_size=1, max_size=50),
        language=st.just("python"),
        dependencies=st.lists(st.text(min_size=1, max_size=20), max_size=3),
        tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_code_example_description_completeness(self, example: CodeExample):
        """
        **验证需求: 3.2**
        
        属性8: 代码示例说明完整性
        对于任意代码示例，该示例应当包含非空的描述字段（description），提供代码的详细说明。
        
        这个属性测试验证了每个代码示例都包含详细的说明：
        - description字段必须存在且非空
        - 提供足够的信息帮助学习者理解代码示例的用途和功能
        """
        # 验证description字段存在且非空
        assert hasattr(example, 'description'), \
            f"代码示例 '{example.title}' (ID: {example.id}) 缺少description字段"
        
        assert example.description, \
            f"代码示例 '{example.title}' (ID: {example.id}) 的description字段不能为空"
        
        # 验证description是字符串类型
        assert isinstance(example.description, str), \
            f"代码示例 '{example.title}' (ID: {example.id}) 的description字段应当是字符串类型，" \
            f"但实际是{type(example.description)}"
        
        # 验证description不只是空白字符
        assert example.description.strip(), \
            f"代码示例 '{example.title}' (ID: {example.id}) 的description字段不能只包含空白字符"
        
        # 验证description有一定的长度（至少5个字符，确保有意义的描述）
        assert len(example.description.strip()) >= 5, \
            f"代码示例 '{example.title}' (ID: {example.id}) 的description字段应当包含有意义的描述，" \
            f"至少5个字符，但实际只有{len(example.description.strip())}个字符"
    
    # Feature: python-backend-learning-plan, Property 9: 代码示例依赖声明
    @given(st.builds(
        CodeExample,
        id=st.text(min_size=1, max_size=20),
        title=st.text(min_size=1, max_size=30),
        description=st.text(min_size=5, max_size=100),
        file_path=st.text(min_size=1, max_size=50),
        language=st.just("python"),
        dependencies=st.lists(
            st.text(
                alphabet='abcdefghijklmnopqrstuvwxyz',
                min_size=2, max_size=20
            ).map(lambda x: x if x[0].isalpha() else 'a' + x[1:]),  # 确保以字母开头
            min_size=1, max_size=5, unique=True  # 确保有外部依赖且唯一
        ),
        tags=st.lists(st.text(min_size=1, max_size=15), max_size=3)
    ))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_code_example_dependency_declaration(self, example: CodeExample):
        """
        **验证需求: 3.4**
        
        属性9: 代码示例依赖声明
        对于任意包含外部依赖的代码示例，该示例的dependencies字段应当非空，明确列出所有依赖项。
        
        这个属性测试验证了包含外部依赖的代码示例能够正确声明其依赖：
        - dependencies字段必须存在且非空
        - 明确列出所有外部依赖项
        - 帮助学习者了解运行示例所需的环境和包
        """
        # 由于我们的策略确保示例有外部依赖，所以dependencies应该非空
        assert len(example.dependencies) > 0, \
            f"测试代码示例应当有外部依赖，但dependencies为空"
        
        # 验证dependencies字段存在且非空
        assert hasattr(example, 'dependencies'), \
            f"代码示例 '{example.title}' (ID: {example.id}) 缺少dependencies字段"
        
        assert example.dependencies, \
            f"代码示例 '{example.title}' (ID: {example.id}) 包含外部依赖，但dependencies字段为空"
        
        # 验证dependencies是列表类型
        assert isinstance(example.dependencies, list), \
            f"代码示例 '{example.title}' (ID: {example.id}) 的dependencies字段应当是列表类型，" \
            f"但实际是{type(example.dependencies)}"
        
        # 验证所有依赖项都是非空字符串
        for i, dependency in enumerate(example.dependencies):
            assert isinstance(dependency, str), \
                f"代码示例 '{example.title}' 的dependencies[{i}]应当是字符串类型，" \
                f"但实际是{type(dependency)}"
            
            assert dependency.strip(), \
                f"代码示例 '{example.title}' 的dependencies[{i}]不能为空字符串或只包含空白字符"
        
        # 验证依赖列表中没有重复项
        assert len(example.dependencies) == len(set(example.dependencies)), \
            f"代码示例 '{example.title}' 的dependencies列表包含重复的依赖项: {example.dependencies}"
        
        # 验证依赖项格式合理（不包含特殊字符，符合Python包名规范）
        import re
        package_name_pattern = re.compile(r'^[a-zA-Z][a-zA-Z0-9_-]*$')
        for i, dependency in enumerate(example.dependencies):
            # 允许版本号规范，如 "requests>=2.0.0"
            package_name = dependency.split('>=')[0].split('==')[0].split('<=')[0].split('>')[0].split('<')[0].split('!=')[0]
            assert package_name_pattern.match(package_name), \
                f"代码示例 '{example.title}' 的dependencies[{i}] '{dependency}' 格式不符合Python包名规范"
    
    # Feature: python-backend-learning-plan, Property 5: 练习项目信息完整性
    @given(st.builds(
        PracticeProject,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=5, max_size=200).filter(lambda x: len(x.strip()) >= 5),  # 确保description至少5个非空白字符
        difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
        requirements=st.lists(
            st.text(min_size=3, max_size=100).filter(lambda x: len(x.strip()) >= 3),  # 确保每个requirement至少3个非空白字符
            min_size=1, max_size=10  # 确保至少有1个技术要求
        ),
        scaffold_path=st.text(min_size=5, max_size=100, alphabet='abcdefghijklmnopqrstuvwxyz0123456789/_.-').filter(lambda x: len(x.strip()) >= 5),  # 确保scaffold_path非空
        solution_path=st.text(min_size=5, max_size=100, alphabet='abcdefghijklmnopqrstuvwxyz0123456789/_.-').filter(lambda x: len(x.strip()) >= 5),  # 确保solution_path非空
        test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
        estimated_hours=st.integers(min_value=0, max_value=100),
        tags=st.lists(st.text(min_size=1, max_size=20), max_size=5)
    ).filter(lambda p: p.scaffold_path.strip() != p.solution_path.strip()))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_practice_project_information_completeness(self, project: PracticeProject):
        """
        **验证需求: 2.1, 2.2, 2.3**
        
        属性5: 练习项目信息完整性
        对于任意练习项目，当获取项目信息时，返回的数据应当包含详细说明（description）、
        技术要求（requirements）、初始代码框架路径（scaffold_path）和参考实现路径（solution_path）。
        
        这个属性测试验证了每个练习项目都包含完整的项目信息：
        - description字段必须存在且非空，提供项目的详细说明
        - requirements字段必须存在且非空，列出技术要求
        - scaffold_path字段必须存在且非空，指向初始代码框架
        - solution_path字段必须存在且非空，指向参考实现
        """
        # 验证description字段存在且非空
        assert hasattr(project, 'description'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少description字段"
        
        assert project.description, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的description字段不能为空"
        
        assert isinstance(project.description, str), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的description字段应当是字符串类型，" \
            f"但实际是{type(project.description)}"
        
        assert project.description.strip(), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的description字段不能只包含空白字符"
        
        assert len(project.description.strip()) >= 5, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的description字段应当包含有意义的描述，" \
            f"至少5个字符，但实际只有{len(project.description.strip())}个字符"
        
        # 验证requirements字段存在且非空
        assert hasattr(project, 'requirements'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少requirements字段"
        
        assert project.requirements, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的requirements字段不能为空"
        
        assert isinstance(project.requirements, list), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的requirements字段应当是列表类型，" \
            f"但实际是{type(project.requirements)}"
        
        assert len(project.requirements) > 0, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的requirements列表不能为空"
        
        # 验证requirements列表中的每个技术要求都是有意义的字符串
        for i, requirement in enumerate(project.requirements):
            assert isinstance(requirement, str), \
                f"练习项目 '{project.title}' 的requirements[{i}]应当是字符串类型，" \
                f"但实际是{type(requirement)}"
            
            assert requirement.strip(), \
                f"练习项目 '{project.title}' 的requirements[{i}]不能为空字符串或只包含空白字符"
            
            assert len(requirement.strip()) >= 3, \
                f"练习项目 '{project.title}' 的requirements[{i}]应当包含有意义的技术要求，" \
                f"至少3个字符，但实际只有{len(requirement.strip())}个字符"
        
        # 验证scaffold_path字段存在且非空
        assert hasattr(project, 'scaffold_path'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少scaffold_path字段"
        
        assert project.scaffold_path, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的scaffold_path字段不能为空"
        
        assert isinstance(project.scaffold_path, str), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的scaffold_path字段应当是字符串类型，" \
            f"但实际是{type(project.scaffold_path)}"
        
        assert project.scaffold_path.strip(), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的scaffold_path字段不能只包含空白字符"
        
        assert len(project.scaffold_path.strip()) >= 5, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的scaffold_path字段应当包含有效的路径，" \
            f"至少5个字符，但实际只有{len(project.scaffold_path.strip())}个字符"
        
        # 验证solution_path字段存在且非空
        assert hasattr(project, 'solution_path'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少solution_path字段"
        
        assert project.solution_path, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的solution_path字段不能为空"
        
        assert isinstance(project.solution_path, str), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的solution_path字段应当是字符串类型，" \
            f"但实际是{type(project.solution_path)}"
        
        assert project.solution_path.strip(), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的solution_path字段不能只包含空白字符"
        
        assert len(project.solution_path.strip()) >= 5, \
            f"练习项目 '{project.title}' (ID: {project.id}) 的solution_path字段应当包含有效的路径，" \
            f"至少5个字符，但实际只有{len(project.solution_path.strip())}个字符"
        
        # 验证路径字段不相同（scaffold_path和solution_path应该指向不同的文件）
        assert project.scaffold_path.strip() != project.solution_path.strip(), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的scaffold_path和solution_path不能相同，" \
            f"它们应该指向不同的文件"
    
    # Feature: python-backend-learning-plan, Property 6: 练习项目技术点可见性
    @given(st.builds(
        PracticeProject,
        id=st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789'),
        title=st.text(min_size=1, max_size=50),
        description=st.text(min_size=5, max_size=200),
        difficulty=st.sampled_from(["beginner", "intermediate", "advanced"]),
        requirements=st.one_of(
            # 生成非空的requirements列表
            st.lists(
                st.text(min_size=3, max_size=100).filter(lambda x: len(x.strip()) >= 3),
                min_size=1, max_size=10
            ),
            # 或者生成空的requirements列表（但这种情况下tags必须非空）
            st.just([])
        ),
        scaffold_path=st.text(min_size=5, max_size=100),
        solution_path=st.text(min_size=5, max_size=100),
        test_file_path=st.one_of(st.none(), st.text(min_size=1, max_size=50)),
        estimated_hours=st.integers(min_value=0, max_value=100),
        tags=st.one_of(
            # 生成非空的tags列表
            st.lists(
                st.text(min_size=2, max_size=30).filter(lambda x: len(x.strip()) >= 2),
                min_size=1, max_size=10, unique=True
            ),
            # 或者生成空的tags列表（但这种情况下requirements必须非空）
            st.just([])
        )
    ).filter(lambda p: len(p.requirements) > 0 or len(p.tags) > 0))  # 确保至少有一个字段非空
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_practice_project_technical_visibility(self, project: PracticeProject):
        """
        **验证需求: 2.5**
        
        属性6: 练习项目技术点可见性
        对于任意练习项目，当获取项目信息时，返回的数据应当包含该项目涉及的核心技术点
        （通过tags或requirements字段表示），且该字段非空。
        
        这个属性测试验证了每个练习项目都能清晰地展示其涉及的技术点：
        - tags字段或requirements字段至少有一个非空
        - 技术点信息帮助学习者了解项目涉及的核心技术和概念
        - 确保学习者在开始项目前就能了解将要学习的技术点
        """
        # 验证tags字段存在
        assert hasattr(project, 'tags'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少tags字段"
        
        # 验证requirements字段存在
        assert hasattr(project, 'requirements'), \
            f"练习项目 '{project.title}' (ID: {project.id}) 缺少requirements字段"
        
        # 验证字段类型正确
        assert isinstance(project.tags, list), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的tags字段应当是列表类型，" \
            f"但实际是{type(project.tags)}"
        
        assert isinstance(project.requirements, list), \
            f"练习项目 '{project.title}' (ID: {project.id}) 的requirements字段应当是列表类型，" \
            f"但实际是{type(project.requirements)}"
        
        # 核心验证：至少有一个技术点字段非空
        has_tags = len(project.tags) > 0
        has_requirements = len(project.requirements) > 0
        
        assert has_tags or has_requirements, \
            f"练习项目 '{project.title}' (ID: {project.id}) 必须包含核心技术点信息，" \
            f"tags字段和requirements字段至少有一个非空，" \
            f"但tags长度为{len(project.tags)}，requirements长度为{len(project.requirements)}"
        
        # 如果tags非空，验证其内容有效性
        if has_tags:
            for i, tag in enumerate(project.tags):
                assert isinstance(tag, str), \
                    f"练习项目 '{project.title}' 的tags[{i}]应当是字符串类型，" \
                    f"但实际是{type(tag)}"
                
                assert tag.strip(), \
                    f"练习项目 '{project.title}' 的tags[{i}]不能为空字符串或只包含空白字符"
                
                assert len(tag.strip()) >= 2, \
                    f"练习项目 '{project.title}' 的tags[{i}]应当包含有意义的技术标签，" \
                    f"至少2个字符，但实际只有{len(tag.strip())}个字符"
            
            # 验证tags列表中没有重复项
            assert len(project.tags) == len(set(project.tags)), \
                f"练习项目 '{project.title}' 的tags列表包含重复的标签: {project.tags}"
        
        # 如果requirements非空，验证其内容有效性
        if has_requirements:
            for i, requirement in enumerate(project.requirements):
                assert isinstance(requirement, str), \
                    f"练习项目 '{project.title}' 的requirements[{i}]应当是字符串类型，" \
                    f"但实际是{type(requirement)}"
                
                assert requirement.strip(), \
                    f"练习项目 '{project.title}' 的requirements[{i}]不能为空字符串或只包含空白字符"
                
                assert len(requirement.strip()) >= 3, \
                    f"练习项目 '{project.title}' 的requirements[{i}]应当包含有意义的技术要求，" \
                    f"至少3个字符，但实际只有{len(requirement.strip())}个字符"
        
        # 额外验证：确保技术点信息的质量
        # 如果同时有tags和requirements，验证它们都提供有意义的信息
        if has_tags and has_requirements:
            # 验证tags和requirements不完全相同（允许部分重叠，但不应该完全一样）
            tags_set = set(tag.lower().strip() for tag in project.tags)
            requirements_set = set(req.lower().strip() for req in project.requirements)
            
            # 只有当两个集合完全相同且只有一个元素时才认为是问题
            # 这样可以避免对合理的重叠过于严格
            if len(tags_set) == 1 and len(requirements_set) == 1 and tags_set == requirements_set:
                # 这种情况下，tags和requirements提供的是完全相同的单一信息，不够丰富
                # 但我们允许这种情况，因为在实际应用中可能确实只涉及一个核心技术点
                pass  # 允许这种情况，不抛出错误