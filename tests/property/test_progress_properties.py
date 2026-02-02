"""进度属性测试

基于属性的测试，验证进度跟踪器的正确性属性。
"""

import pytest
from hypothesis import given, strategies as st, settings
from pathlib import Path
import tempfile
import os

from src.progress_tracker import ProgressTracker
from src.models import ModuleProgress


class TestProgressProperties:
    """进度属性测试类"""
    
    # Feature: python-backend-learning-plan, Property 10: 模块完成状态更新
    @given(st.text(min_size=1, max_size=50, alphabet='abcdefghijklmnopqrstuvwxyz0123456789-_'))
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_module_completion_status_update(self, module_id: str):
        """
        **验证需求: 4.1**
        
        属性10: 模块完成状态更新
        对于任意模块ID，当调用mark_module_complete标记模块完成后，
        再次查询该模块的进度状态应当返回"completed"。
        
        这个属性测试验证了ProgressTracker.mark_module_complete()方法的核心功能：
        无论模块ID是什么，标记完成后查询状态都应该返回"completed"。
        """
        # 创建临时文件用于测试
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # 创建进度跟踪器实例
            tracker = ProgressTracker(storage_path=temp_path)
            
            # 标记模块完成
            tracker.mark_module_complete(module_id)
            
            # 查询模块进度状态
            progress = tracker.get_module_progress(module_id)
            
            # 验证状态为"completed"
            assert progress.status == "completed", \
                f"模块 '{module_id}' 被标记为完成后，状态应当为'completed'，但实际为'{progress.status}'"
            
            # 验证模块ID正确
            assert progress.module_id == module_id, \
                f"返回的进度对象的module_id应当为'{module_id}'，但实际为'{progress.module_id}'"
            
            # 验证完成时间已设置
            assert progress.completed_at is not None, \
                f"模块 '{module_id}' 被标记为完成后，completed_at字段应当被设置，但为None"
            
            # 验证开始时间已设置
            assert progress.started_at is not None, \
                f"模块 '{module_id}' 被标记为完成后，started_at字段应当被设置，但为None"
            
            # 验证该模块在已完成模块集合中
            completed_modules = tracker.get_completed_modules()
            assert module_id in completed_modules, \
                f"模块 '{module_id}' 被标记为完成后，应当在已完成模块集合中，但不在集合 {completed_modules} 中"
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    # Feature: python-backend-learning-plan, Property 12: 项目完成更新模块进度
    @given(
        module_id=st.text(min_size=1, max_size=50, alphabet='abcdefghijklmnopqrstuvwxyz0123456789-_'),
        project_id=st.text(min_size=1, max_size=50, alphabet='abcdefghijklmnopqrstuvwxyz0123456789-_')
    )
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_project_completion_updates_module_progress(self, module_id: str, project_id: str):
        """
        **验证需求: 4.3**
        
        属性12: 项目完成更新模块进度
        对于任意模块ID和项目ID，当调用mark_project_complete标记项目完成后，
        查询该模块的进度应当在completed_projects集合中包含该项目ID。
        
        这个属性测试验证了ProgressTracker.mark_project_complete()方法的核心功能：
        无论模块ID和项目ID是什么，标记项目完成后都应该在模块的completed_projects集合中找到该项目。
        """
        # 创建临时文件用于测试
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # 创建进度跟踪器实例
            tracker = ProgressTracker(storage_path=temp_path)
            
            # 标记项目完成
            tracker.mark_project_complete(module_id, project_id)
            
            # 查询模块进度
            progress = tracker.get_module_progress(module_id)
            
            # 验证项目ID在completed_projects集合中
            assert project_id in progress.completed_projects, \
                f"项目 '{project_id}' 被标记为完成后，应当在模块 '{module_id}' 的completed_projects集合中，" \
                f"但不在集合 {progress.completed_projects} 中"
            
            # 验证模块ID正确
            assert progress.module_id == module_id, \
                f"返回的进度对象的module_id应当为'{module_id}'，但实际为'{progress.module_id}'"
            
            # 验证模块状态为"in_progress"（除非之前已经完成）
            assert progress.status in ["in_progress", "completed"], \
                f"标记项目完成后，模块状态应当为'in_progress'或'completed'，但实际为'{progress.status}'"
            
            # 验证开始时间已设置
            assert progress.started_at is not None, \
                f"标记项目完成后，模块 '{module_id}' 的started_at字段应当被设置，但为None"
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    # Feature: python-backend-learning-plan, Property 11: 整体进度计算正确性
    @given(
        total_modules=st.integers(min_value=1, max_value=20),
        completed_count=st.integers(min_value=0, max_value=20)
    )
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_overall_progress_calculation_correctness(self, total_modules: int, completed_count: int):
        """
        **验证需求: 4.2**
        
        属性11: 整体进度计算正确性
        对于任意学习进度状态，整体进度百分比应当等于（已完成模块数量 / 总模块数量）× 100。
        
        这个属性测试验证了ProgressTracker.get_overall_progress()方法的计算正确性：
        无论完成了多少模块，计算出的百分比都应该准确反映完成比例。
        """
        # 确保completed_count不超过total_modules
        actual_completed_count = min(completed_count, total_modules)
        
        # 创建临时文件用于测试
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # 创建进度跟踪器实例
            tracker = ProgressTracker(storage_path=temp_path)
            
            # 标记指定数量的模块为完成状态
            for i in range(actual_completed_count):
                module_id = f"module-{i:03d}"
                tracker.mark_module_complete(module_id)
            
            # 计算整体进度
            progress_percentage = tracker.get_overall_progress(total_modules=total_modules)
            
            # 计算预期的进度百分比
            expected_percentage = (actual_completed_count / total_modules) * 100.0
            
            # 验证计算结果正确（允许浮点数精度误差）
            assert abs(progress_percentage - expected_percentage) < 0.0001, \
                f"整体进度计算错误：已完成 {actual_completed_count} 个模块，总共 {total_modules} 个模块，" \
                f"预期进度为 {expected_percentage}%，但实际计算结果为 {progress_percentage}%"
            
            # 验证进度百分比在有效范围内
            assert 0.0 <= progress_percentage <= 100.0, \
                f"进度百分比应当在0.0到100.0之间，但实际为 {progress_percentage}"
            
            # 验证边界情况
            if actual_completed_count == 0:
                assert progress_percentage == 0.0, \
                    f"没有完成任何模块时，进度应当为0.0%，但实际为 {progress_percentage}%"
            
            if actual_completed_count == total_modules:
                assert progress_percentage == 100.0, \
                    f"完成所有模块时，进度应当为100.0%，但实际为 {progress_percentage}%"
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    
    # Feature: python-backend-learning-plan, Property 13: 进度数据持久化往返一致性
    @given(
        module_data=st.lists(
            st.tuples(
                st.text(min_size=1, max_size=30, alphabet='abcdefghijklmnopqrstuvwxyz0123456789-_'),  # module_id
                st.sampled_from(["not_started", "in_progress", "completed"]),  # status
                st.sets(
                    st.text(min_size=1, max_size=20, alphabet='abcdefghijklmnopqrstuvwxyz0123456789-_'),
                    max_size=5
                )  # completed_projects
            ),
            min_size=0, max_size=10, unique_by=lambda x: x[0]  # 确保module_id唯一
        )
    )
    @settings(max_examples=100)  # 确保运行至少100次迭代
    def test_progress_persistence_roundtrip_consistency(self, module_data):
        """
        **验证需求: 4.4, 4.5**
        
        属性13: 进度数据持久化往返一致性
        对于任意有效的学习进度对象，将其保存到文件然后重新加载，
        应当得到等价的进度对象（所有模块状态和完成项目集合保持一致）。
        
        这个属性测试验证了ProgressTracker的save_progress()和load_progress()方法的一致性：
        保存和加载操作应该是可逆的，不会丢失或改变任何进度数据。
        """
        # 创建临时文件用于测试
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            temp_path = temp_file.name
        
        try:
            # 创建第一个进度跟踪器实例并设置数据
            tracker1 = ProgressTracker(storage_path=temp_path, learner_id="test_user")
            
            # 根据测试数据设置进度
            for module_id, status, completed_projects in module_data:
                if status == "completed":
                    # 先添加项目，再标记模块完成
                    for project_id in completed_projects:
                        tracker1.mark_project_complete(module_id, project_id)
                    tracker1.mark_module_complete(module_id)
                elif status == "in_progress":
                    # 只添加项目，不完成模块
                    for project_id in completed_projects:
                        tracker1.mark_project_complete(module_id, project_id)
                # not_started状态不需要特殊处理
            
            # 保存进度数据
            tracker1.save_progress()
            
            # 创建第二个进度跟踪器实例并加载数据
            tracker2 = ProgressTracker(storage_path=temp_path, learner_id="test_user")
            tracker2.load_progress()
            
            # 验证数据一致性
            assert len(tracker2.progress_data) == len(tracker1.progress_data), \
                f"加载后的进度数据模块数量不一致：原始 {len(tracker1.progress_data)}，加载后 {len(tracker2.progress_data)}"
            
            # 验证每个模块的进度数据
            for module_id in tracker1.progress_data:
                assert module_id in tracker2.progress_data, \
                    f"模块 '{module_id}' 在加载后的进度数据中丢失"
                
                original_progress = tracker1.progress_data[module_id]
                loaded_progress = tracker2.progress_data[module_id]
                
                # 验证模块ID
                assert loaded_progress.module_id == original_progress.module_id, \
                    f"模块 '{module_id}' 的module_id字段不一致"
                
                # 验证状态
                assert loaded_progress.status == original_progress.status, \
                    f"模块 '{module_id}' 的状态不一致：原始 '{original_progress.status}'，加载后 '{loaded_progress.status}'"
                
                # 验证已完成项目集合
                assert loaded_progress.completed_projects == original_progress.completed_projects, \
                    f"模块 '{module_id}' 的completed_projects不一致：" \
                    f"原始 {original_progress.completed_projects}，加载后 {loaded_progress.completed_projects}"
            
            # 验证已完成模块集合一致性
            original_completed = tracker1.get_completed_modules()
            loaded_completed = tracker2.get_completed_modules()
            assert loaded_completed == original_completed, \
                f"已完成模块集合不一致：原始 {original_completed}，加载后 {loaded_completed}"
            
            # 验证整体进度计算一致性（如果有模块数据）
            if module_data:
                total_modules = len(module_data)
                original_progress_pct = tracker1.get_overall_progress(total_modules)
                loaded_progress_pct = tracker2.get_overall_progress(total_modules)
                assert abs(original_progress_pct - loaded_progress_pct) < 0.0001, \
                    f"整体进度百分比不一致：原始 {original_progress_pct}%，加载后 {loaded_progress_pct}%"
            
        finally:
            # 清理临时文件
            if os.path.exists(temp_path):
                os.unlink(temp_path)