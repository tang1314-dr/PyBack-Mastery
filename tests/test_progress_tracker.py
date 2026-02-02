"""测试进度跟踪器"""

import json
import pytest
from datetime import datetime
from pathlib import Path

from src.progress_tracker import ProgressTracker
from src.models import ModuleProgress


class TestProgressTrackerInit:
    """测试ProgressTracker初始化"""
    
    def test_init_with_storage_path(self, temp_progress_file: Path):
        """测试使用存储路径初始化"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        assert tracker.storage_path == str(temp_progress_file)
        assert tracker.learner_id == "default"
        assert tracker.progress_data == {}
    
    def test_init_with_custom_learner_id(self, temp_progress_file: Path):
        """测试使用自定义学习者ID初始化"""
        tracker = ProgressTracker(
            storage_path=str(temp_progress_file),
            learner_id="test-user"
        )
        
        assert tracker.learner_id == "test-user"


class TestMarkModuleComplete:
    """测试标记模块完成功能"""
    
    def test_mark_new_module_complete(self, temp_progress_file: Path):
        """测试标记新模块为完成状态"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        tracker.mark_module_complete(module_id)
        
        assert module_id in tracker.progress_data
        progress = tracker.progress_data[module_id]
        assert progress.module_id == module_id
        assert progress.status == "completed"
        assert progress.started_at is not None
        assert progress.completed_at is not None
    
    def test_mark_existing_module_complete(self, temp_progress_file: Path):
        """测试标记已存在的模块为完成状态"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        # 先标记项目完成（模块状态为in_progress）
        tracker.mark_project_complete(module_id, "project-01")
        original_started_at = tracker.progress_data[module_id].started_at
        
        # 再标记模块完成
        tracker.mark_module_complete(module_id)
        
        progress = tracker.progress_data[module_id]
        assert progress.status == "completed"
        assert progress.completed_at is not None
        assert progress.started_at == original_started_at  # 保持原始开始时间
    
    def test_mark_multiple_modules_complete(self, temp_progress_file: Path):
        """测试标记多个模块为完成状态"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.mark_module_complete("module-01")
        tracker.mark_module_complete("module-02")
        tracker.mark_module_complete("module-03")
        
        assert len(tracker.progress_data) == 3
        assert all(
            tracker.progress_data[mid].status == "completed"
            for mid in ["module-01", "module-02", "module-03"]
        )
    
    def test_mark_module_complete_without_started_at(self, temp_progress_file: Path):
        """测试标记没有started_at的模块为完成状态"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        # 手动创建一个没有started_at的进度记录
        tracker.progress_data[module_id] = ModuleProgress(
            module_id=module_id,
            status="in_progress",
            completed_projects=set(),
            started_at=None  # 没有开始时间
        )
        
        # 标记完成
        tracker.mark_module_complete(module_id)
        
        progress = tracker.progress_data[module_id]
        assert progress.status == "completed"
        assert progress.started_at is not None  # 应该设置开始时间
        assert progress.completed_at is not None


class TestMarkProjectComplete:
    """测试标记项目完成功能"""
    
    def test_mark_project_complete_for_new_module(self, temp_progress_file: Path):
        """测试为新模块标记项目完成"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        project_id = "project-01"
        
        tracker.mark_project_complete(module_id, project_id)
        
        assert module_id in tracker.progress_data
        progress = tracker.progress_data[module_id]
        assert progress.module_id == module_id
        assert progress.status == "in_progress"
        assert project_id in progress.completed_projects
        assert progress.started_at is not None
        assert progress.completed_at is None
    
    def test_mark_project_complete_for_existing_module(self, temp_progress_file: Path):
        """测试为已存在的模块标记项目完成"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        # 先标记第一个项目完成
        tracker.mark_project_complete(module_id, "project-01")
        original_started_at = tracker.progress_data[module_id].started_at
        
        # 再标记第二个项目完成
        tracker.mark_project_complete(module_id, "project-02")
        
        progress = tracker.progress_data[module_id]
        assert "project-01" in progress.completed_projects
        assert "project-02" in progress.completed_projects
        assert len(progress.completed_projects) == 2
        assert progress.started_at == original_started_at  # 保持原始开始时间
    
    def test_mark_same_project_complete_twice(self, temp_progress_file: Path):
        """测试重复标记同一项目完成"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        project_id = "project-01"
        
        tracker.mark_project_complete(module_id, project_id)
        tracker.mark_project_complete(module_id, project_id)
        
        progress = tracker.progress_data[module_id]
        assert len(progress.completed_projects) == 1
        assert project_id in progress.completed_projects
    
    def test_mark_multiple_projects_for_multiple_modules(self, temp_progress_file: Path):
        """测试为多个模块标记多个项目完成"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.mark_project_complete("module-01", "project-01")
        tracker.mark_project_complete("module-01", "project-02")
        tracker.mark_project_complete("module-02", "project-03")
        
        assert len(tracker.progress_data) == 2
        assert len(tracker.progress_data["module-01"].completed_projects) == 2
        assert len(tracker.progress_data["module-02"].completed_projects) == 1
    
    def test_mark_project_complete_for_not_started_module(self, temp_progress_file: Path):
        """测试为未开始状态的模块标记项目完成"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        # 手动创建一个not_started状态的进度记录
        tracker.progress_data[module_id] = ModuleProgress(
            module_id=module_id,
            status="not_started",
            completed_projects=set(),
            started_at=None
        )
        
        # 标记项目完成
        tracker.mark_project_complete(module_id, "project-01")
        
        progress = tracker.progress_data[module_id]
        assert progress.status == "in_progress"  # 状态应该更新为in_progress
        assert "project-01" in progress.completed_projects
        assert progress.started_at is not None  # 应该设置开始时间


class TestGetModuleProgress:
    """测试获取模块进度功能"""
    
    def test_get_progress_for_nonexistent_module(self, temp_progress_file: Path):
        """测试获取不存在的模块进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        progress = tracker.get_module_progress("module-99")
        
        assert progress.module_id == "module-99"
        assert progress.status == "not_started"
        assert len(progress.completed_projects) == 0
        assert progress.started_at is None
        assert progress.completed_at is None
    
    def test_get_progress_for_existing_module(self, temp_progress_file: Path):
        """测试获取已存在的模块进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        tracker.mark_project_complete(module_id, "project-01")
        
        progress = tracker.get_module_progress(module_id)
        
        assert progress.module_id == module_id
        assert progress.status == "in_progress"
        assert "project-01" in progress.completed_projects
    
    def test_get_progress_for_completed_module(self, temp_progress_file: Path):
        """测试获取已完成模块的进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        tracker.mark_module_complete(module_id)
        
        progress = tracker.get_module_progress(module_id)
        
        assert progress.status == "completed"
        assert progress.completed_at is not None


class TestGetCompletedModules:
    """测试获取已完成模块集合功能"""
    
    def test_get_completed_modules_when_empty(self, temp_progress_file: Path):
        """测试没有完成任何模块时"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        completed = tracker.get_completed_modules()
        
        assert completed == set()
    
    def test_get_completed_modules_with_one_completed(self, temp_progress_file: Path):
        """测试有一个完成的模块时"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.mark_module_complete("module-01")
        
        completed = tracker.get_completed_modules()
        
        assert completed == {"module-01"}
    
    def test_get_completed_modules_with_multiple_completed(self, temp_progress_file: Path):
        """测试有多个完成的模块时"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.mark_module_complete("module-01")
        tracker.mark_module_complete("module-02")
        tracker.mark_module_complete("module-03")
        
        completed = tracker.get_completed_modules()
        
        assert completed == {"module-01", "module-02", "module-03"}
    
    def test_get_completed_modules_excludes_in_progress(self, temp_progress_file: Path):
        """测试已完成模块集合不包含进行中的模块"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.mark_module_complete("module-01")
        tracker.mark_project_complete("module-02", "project-01")  # in_progress
        tracker.mark_module_complete("module-03")
        
        completed = tracker.get_completed_modules()
        
        assert completed == {"module-01", "module-03"}
        assert "module-02" not in completed


class TestGetOverallProgress:
    """测试获取整体进度功能"""
    
    def test_overall_progress_with_no_modules(self, temp_progress_file: Path):
        """测试没有模块时的整体进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        progress = tracker.get_overall_progress(total_modules=0)
        
        assert progress == 0.0
    
    def test_overall_progress_with_no_completed_modules(self, temp_progress_file: Path):
        """测试没有完成任何模块时的整体进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 标记一些项目完成，但不完成模块
        tracker.mark_project_complete("module-01", "project-01")
        tracker.mark_project_complete("module-02", "project-02")
        
        progress = tracker.get_overall_progress(total_modules=5)
        
        assert progress == 0.0
    
    def test_overall_progress_with_some_completed_modules(self, temp_progress_file: Path):
        """测试完成部分模块时的整体进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 完成2个模块，总共5个模块
        tracker.mark_module_complete("module-01")
        tracker.mark_module_complete("module-02")
        
        progress = tracker.get_overall_progress(total_modules=5)
        
        assert progress == 40.0  # 2/5 * 100 = 40%
    
    def test_overall_progress_with_all_completed_modules(self, temp_progress_file: Path):
        """测试完成所有模块时的整体进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 完成所有3个模块
        tracker.mark_module_complete("module-01")
        tracker.mark_module_complete("module-02")
        tracker.mark_module_complete("module-03")
        
        progress = tracker.get_overall_progress(total_modules=3)
        
        assert progress == 100.0
    
    def test_overall_progress_calculation_accuracy(self, temp_progress_file: Path):
        """测试整体进度计算的准确性"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 完成1个模块，总共3个模块
        tracker.mark_module_complete("module-01")
        
        progress = tracker.get_overall_progress(total_modules=3)
        
        # 1/3 * 100 = 33.333...
        assert abs(progress - 33.333333333333336) < 0.0001


class TestSaveProgress:
    """测试保存进度功能"""
    
    def test_save_progress_creates_file(self, temp_progress_file: Path):
        """测试保存进度会创建文件"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.mark_module_complete("module-01")
        
        tracker.save_progress()
        
        assert Path(temp_progress_file).exists()
    
    def test_save_progress_creates_directory(self, tmp_path: Path):
        """测试保存进度会创建不存在的目录"""
        nested_path = tmp_path / "nested" / "dir" / "progress.json"
        tracker = ProgressTracker(storage_path=str(nested_path))
        tracker.mark_module_complete("module-01")
        
        tracker.save_progress()
        
        assert nested_path.exists()
        assert nested_path.parent.exists()
    
    def test_save_progress_content_format(self, temp_progress_file: Path):
        """测试保存的进度数据格式正确"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file), learner_id="test-user")
        tracker.mark_module_complete("module-01")
        tracker.mark_project_complete("module-02", "project-01")
        
        tracker.save_progress()
        
        # 读取并验证JSON格式
        with open(temp_progress_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert data["learner_id"] == "test-user"
        assert "modules" in data
        assert "module-01" in data["modules"]
        assert "module-02" in data["modules"]
        assert data["modules"]["module-01"]["status"] == "completed"
        assert data["modules"]["module-02"]["status"] == "in_progress"
        assert "project-01" in data["modules"]["module-02"]["completed_projects"]
    
    def test_save_progress_with_empty_data(self, temp_progress_file: Path):
        """测试保存空进度数据"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        tracker.save_progress()
        
        with open(temp_progress_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert data["modules"] == {}
    
    def test_save_progress_with_datetime_fields(self, temp_progress_file: Path):
        """测试保存包含日期时间字段的进度数据"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.mark_module_complete("module-01")
        
        tracker.save_progress()
        
        with open(temp_progress_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        module_data = data["modules"]["module-01"]
        assert module_data["started_at"] is not None
        assert module_data["completed_at"] is not None
        # 验证日期时间格式（ISO格式）
        assert "T" in module_data["started_at"]
        assert "T" in module_data["completed_at"]
    
    def test_save_progress_permission_error(self, tmp_path: Path):
        """测试保存进度时的权限错误处理"""
        import os
        import stat
        from src.exceptions import LearningPlanError
        
        # 创建一个只读目录
        readonly_dir = tmp_path / "readonly"
        readonly_dir.mkdir()
        progress_file = readonly_dir / "progress.json"
        
        # 移除目录的写权限
        os.chmod(readonly_dir, stat.S_IRUSR | stat.S_IXUSR)
        
        tracker = ProgressTracker(storage_path=str(progress_file))
        tracker.mark_module_complete("module-01")
        
        try:
            # 应该抛出LearningPlanError
            with pytest.raises(LearningPlanError) as exc_info:
                tracker.save_progress()
            
            assert "无法保存学习进度" in str(exc_info.value)
        finally:
            # 恢复权限以便清理
            os.chmod(readonly_dir, stat.S_IRWXU)


class TestLoadProgress:
    """测试加载进度功能"""
    
    def test_load_progress_from_nonexistent_file(self, temp_progress_file: Path):
        """测试从不存在的文件加载进度"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 不应该抛出异常
        tracker.load_progress()
        
        assert tracker.progress_data == {}
    
    def test_load_progress_from_valid_file(self, temp_progress_file: Path):
        """测试从有效文件加载进度"""
        # 先保存一些进度数据
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_module_complete("module-01")
        tracker1.mark_project_complete("module-02", "project-01")
        tracker1.save_progress()
        
        # 创建新的tracker并加载
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        
        assert len(tracker2.progress_data) == 2
        assert tracker2.progress_data["module-01"].status == "completed"
        assert tracker2.progress_data["module-02"].status == "in_progress"
        assert "project-01" in tracker2.progress_data["module-02"].completed_projects
    
    def test_load_progress_preserves_datetime_fields(self, temp_progress_file: Path):
        """测试加载进度保留日期时间字段"""
        # 保存进度
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_module_complete("module-01")
        original_started_at = tracker1.progress_data["module-01"].started_at
        original_completed_at = tracker1.progress_data["module-01"].completed_at
        tracker1.save_progress()
        
        # 加载进度
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        
        loaded_progress = tracker2.progress_data["module-01"]
        assert loaded_progress.started_at is not None
        assert loaded_progress.completed_at is not None
        # 验证时间戳相近（允许微小差异）
        assert abs((loaded_progress.started_at - original_started_at).total_seconds()) < 1
        assert abs((loaded_progress.completed_at - original_completed_at).total_seconds()) < 1
    
    def test_load_progress_from_corrupted_file(self, temp_progress_file: Path):
        """测试从损坏的文件加载进度"""
        # 写入无效的JSON数据
        with open(temp_progress_file, 'w') as f:
            f.write("{ invalid json }")
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 不应该抛出异常
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
    
    def test_load_progress_from_file_with_missing_fields(self, temp_progress_file: Path):
        """测试从缺少字段的文件加载进度"""
        # 写入缺少某些字段的数据
        incomplete_data = {
            "learner_id": "test",
            "modules": {
                "module-01": {
                    "module_id": "module-01",
                    "status": "completed"
                    # 缺少 completed_projects, started_at, completed_at
                }
            }
        }
        with open(temp_progress_file, 'w') as f:
            json.dump(incomplete_data, f)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.load_progress()
        
        # 应该能够加载，使用默认值
        assert "module-01" in tracker.progress_data
        assert tracker.progress_data["module-01"].status == "completed"
        assert tracker.progress_data["module-01"].completed_projects == set()
    
    def test_load_progress_with_completed_projects_set(self, temp_progress_file: Path):
        """测试加载包含已完成项目集合的进度"""
        # 保存包含多个项目的进度
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_project_complete("module-01", "project-01")
        tracker1.mark_project_complete("module-01", "project-02")
        tracker1.mark_project_complete("module-01", "project-03")
        tracker1.save_progress()
        
        # 加载进度
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        
        completed_projects = tracker2.progress_data["module-01"].completed_projects
        assert len(completed_projects) == 3
        assert "project-01" in completed_projects
        assert "project-02" in completed_projects
        assert "project-03" in completed_projects


class TestProgressPersistenceRoundTrip:
    """测试进度数据持久化往返一致性"""
    
    def test_save_and_load_roundtrip(self, temp_progress_file: Path):
        """测试保存和加载的往返一致性"""
        # 创建并保存进度
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file), learner_id="user1")
        tracker1.mark_module_complete("module-01")
        tracker1.mark_module_complete("module-02")
        tracker1.mark_project_complete("module-03", "project-01")
        tracker1.mark_project_complete("module-03", "project-02")
        tracker1.save_progress()
        
        # 加载进度
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file), learner_id="user1")
        tracker2.load_progress()
        
        # 验证数据一致性
        assert len(tracker2.progress_data) == len(tracker1.progress_data)
        
        for module_id in tracker1.progress_data:
            assert module_id in tracker2.progress_data
            p1 = tracker1.progress_data[module_id]
            p2 = tracker2.progress_data[module_id]
            assert p1.module_id == p2.module_id
            assert p1.status == p2.status
            assert p1.completed_projects == p2.completed_projects
    
    def test_multiple_save_load_cycles(self, temp_progress_file: Path):
        """测试多次保存和加载循环"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 第一次：完成模块1
        tracker.mark_module_complete("module-01")
        tracker.save_progress()
        tracker.load_progress()
        assert tracker.progress_data["module-01"].status == "completed"
        
        # 第二次：完成模块2
        tracker.mark_module_complete("module-02")
        tracker.save_progress()
        tracker.load_progress()
        assert tracker.progress_data["module-01"].status == "completed"
        assert tracker.progress_data["module-02"].status == "completed"
        
        # 第三次：添加项目
        tracker.mark_project_complete("module-03", "project-01")
        tracker.save_progress()
        tracker.load_progress()
        assert len(tracker.progress_data) == 3
        assert "project-01" in tracker.progress_data["module-03"].completed_projects


class TestProgressDataCorruption:
    """测试进度数据损坏的处理"""
    
    def test_load_progress_with_invalid_json_syntax(self, temp_progress_file: Path):
        """测试加载语法错误的JSON文件"""
        # 写入无效的JSON语法
        with open(temp_progress_file, 'w') as f:
            f.write('{ "learner_id": "test", "modules": { invalid json }')
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 应该能够处理错误，不抛出异常
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
    
    def test_load_progress_with_missing_required_fields(self, temp_progress_file: Path):
        """测试加载缺少必需字段的进度数据"""
        # 写入缺少必需字段的数据
        corrupted_data = {
            "learner_id": "test",
            "modules": {
                "module-01": {
                    # 缺少 module_id 和 status 字段
                    "completed_projects": ["project-01"]
                }
            }
        }
        with open(temp_progress_file, 'w') as f:
            json.dump(corrupted_data, f)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 应该能够处理错误
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
    
    def test_load_progress_with_invalid_datetime_format(self, temp_progress_file: Path):
        """测试加载包含无效日期时间格式的进度数据"""
        corrupted_data = {
            "learner_id": "test",
            "modules": {
                "module-01": {
                    "module_id": "module-01",
                    "status": "completed",
                    "completed_projects": [],
                    "started_at": "invalid-datetime-format",
                    "completed_at": "2024-13-45T25:70:80"  # 无效的日期时间
                }
            }
        }
        with open(temp_progress_file, 'w') as f:
            json.dump(corrupted_data, f)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 应该能够处理错误
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
    
    def test_load_progress_with_wrong_data_types(self, temp_progress_file: Path):
        """测试加载包含错误数据类型的进度数据"""
        corrupted_data = {
            "learner_id": "test",
            "modules": {
                "module-01": {
                    "module_id": 123,  # 应该是字符串
                    "status": ["completed"],  # 应该是字符串
                    "completed_projects": "project-01",  # 应该是列表
                    "started_at": 1234567890,  # 应该是字符串
                    "completed_at": True  # 应该是字符串或None
                }
            }
        }
        with open(temp_progress_file, 'w') as f:
            json.dump(corrupted_data, f)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 应该能够处理错误
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
    
    def test_load_progress_with_empty_file(self, temp_progress_file: Path):
        """测试加载空文件"""
        # 创建空文件
        with open(temp_progress_file, 'w') as f:
            f.write('')
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 应该能够处理错误
        tracker.load_progress()
        
        # 应该初始化为空数据
        assert tracker.progress_data == {}
        
        # 应该创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()


class TestFilePermissionErrors:
    """测试文件权限错误的处理"""
    
    def test_save_progress_to_readonly_directory(self, tmp_path: Path):
        """测试保存进度到只读目录"""
        import os
        import stat
        from src.exceptions import LearningPlanError
        
        # 创建一个只读目录
        readonly_dir = tmp_path / "readonly"
        readonly_dir.mkdir()
        progress_file = readonly_dir / "progress.json"
        
        # 移除目录的写权限
        os.chmod(readonly_dir, stat.S_IRUSR | stat.S_IXUSR)
        
        tracker = ProgressTracker(storage_path=str(progress_file))
        tracker.mark_module_complete("module-01")
        
        try:
            # 应该抛出LearningPlanError
            with pytest.raises(LearningPlanError) as exc_info:
                tracker.save_progress()
            
            assert "无法保存学习进度" in str(exc_info.value)
            assert "请检查文件权限" in str(exc_info.value)
        finally:
            # 恢复权限以便清理
            os.chmod(readonly_dir, stat.S_IRWXU)
    
    def test_save_progress_to_readonly_file(self, temp_progress_file: Path):
        """测试保存进度到只读文件"""
        import os
        import stat
        from src.exceptions import LearningPlanError
        
        # 先创建文件
        with open(temp_progress_file, 'w') as f:
            f.write('{}')
        
        # 设置文件为只读
        os.chmod(temp_progress_file, stat.S_IRUSR)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.mark_module_complete("module-01")
        
        try:
            # 应该抛出LearningPlanError
            with pytest.raises(LearningPlanError) as exc_info:
                tracker.save_progress()
            
            assert "无法保存学习进度" in str(exc_info.value)
        finally:
            # 恢复权限以便清理
            os.chmod(temp_progress_file, stat.S_IRWXU)
    
    def test_save_progress_to_nonexistent_nested_directory(self, tmp_path: Path):
        """测试保存进度到不存在的嵌套目录"""
        # 创建深层嵌套路径
        nested_path = tmp_path / "level1" / "level2" / "level3" / "progress.json"
        
        tracker = ProgressTracker(storage_path=str(nested_path))
        tracker.mark_module_complete("module-01")
        
        # 应该能够创建目录并保存文件
        tracker.save_progress()
        
        assert nested_path.exists()
        assert nested_path.parent.exists()
        
        # 验证文件内容
        with open(nested_path, 'r') as f:
            data = json.load(f)
        assert "module-01" in data["modules"]
    
    def test_save_progress_disk_full_simulation(self, temp_progress_file: Path):
        """测试磁盘空间不足的情况（通过OSError模拟）"""
        from unittest.mock import patch, mock_open
        from src.exceptions import LearningPlanError
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.mark_module_complete("module-01")
        
        # 模拟磁盘空间不足错误
        with patch('builtins.open', mock_open()) as mock_file:
            mock_file.side_effect = OSError("No space left on device")
            
            with pytest.raises(LearningPlanError) as exc_info:
                tracker.save_progress()
            
            assert "保存进度失败" in str(exc_info.value)
            assert "No space left on device" in str(exc_info.value)


class TestProgressDataBackup:
    """测试进度数据备份功能"""
    
    def test_backup_created_on_corrupted_data_load(self, temp_progress_file: Path):
        """测试加载损坏数据时创建备份"""
        # 写入一些有效数据
        original_data = {
            "learner_id": "test",
            "modules": {
                "module-01": {
                    "module_id": "module-01",
                    "status": "completed",
                    "completed_projects": ["project-01"],
                    "started_at": "2024-01-01T10:00:00",
                    "completed_at": "2024-01-01T11:00:00"
                }
            }
        }
        with open(temp_progress_file, 'w') as f:
            json.dump(original_data, f)
        
        # 损坏文件
        with open(temp_progress_file, 'w') as f:
            f.write('{ corrupted json data }')
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.load_progress()
        
        # 验证备份文件存在
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
        
        # 验证备份文件内容是损坏的数据
        with open(backup_path, 'r') as f:
            backup_content = f.read()
        assert "corrupted json data" in backup_content
    
    def test_backup_preserves_original_corrupted_data(self, temp_progress_file: Path):
        """测试备份保留原始损坏数据"""
        corrupted_content = '{ "invalid": json, "data": [1, 2, 3 }'
        
        with open(temp_progress_file, 'w') as f:
            f.write(corrupted_content)
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.load_progress()
        
        # 验证备份文件内容与原始损坏数据一致
        backup_path = Path(f"{temp_progress_file}.backup")
        with open(backup_path, 'r') as f:
            backup_content = f.read()
        
        assert backup_content == corrupted_content
    
    def test_backup_not_created_for_missing_file(self, temp_progress_file: Path):
        """测试文件不存在时不创建备份"""
        # 确保文件不存在
        temp_file_path = Path(temp_progress_file)
        if temp_file_path.exists():
            temp_file_path.unlink()
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        tracker.load_progress()
        
        # 验证没有创建备份文件
        backup_path = Path(f"{temp_progress_file}.backup")
        assert not backup_path.exists()
    
    def test_backup_creation_failure_handling(self, temp_progress_file: Path):
        """测试备份创建失败的处理"""
        from unittest.mock import patch
        
        # 写入损坏的数据
        with open(temp_progress_file, 'w') as f:
            f.write('{ invalid json }')
        
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 模拟备份创建失败
        with patch('shutil.copy', side_effect=OSError("Permission denied")):
            # 应该能够处理备份失败，不抛出异常
            tracker.load_progress()
            
            # 进度数据应该被重置
            assert tracker.progress_data == {}
    
    def test_multiple_backup_attempts(self, temp_progress_file: Path):
        """测试多次备份尝试"""
        # 第一次损坏数据
        with open(temp_progress_file, 'w') as f:
            f.write('{ first corrupted data }')
        
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.load_progress()
        
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
        
        # 第二次损坏数据（覆盖原文件）
        with open(temp_progress_file, 'w') as f:
            f.write('{ second corrupted data }')
        
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        
        # 验证备份文件被更新为最新的损坏数据
        with open(backup_path, 'r') as f:
            backup_content = f.read()
        assert "second corrupted data" in backup_content
    
    def test_backup_with_valid_data_then_corruption(self, temp_progress_file: Path):
        """测试先有有效数据，后来数据损坏的情况"""
        # 先保存有效数据
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_module_complete("module-01")
        tracker1.save_progress()
        
        # 验证可以正常加载
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        assert "module-01" in tracker2.progress_data
        
        # 损坏数据
        with open(temp_progress_file, 'w') as f:
            f.write('{ corrupted after valid data }')
        
        # 加载损坏数据
        tracker3 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker3.load_progress()
        
        # 验证创建了备份
        backup_path = Path(f"{temp_progress_file}.backup")
        assert backup_path.exists()
        
        # 验证进度数据被重置
        assert tracker3.progress_data == {}


class TestProgressTrackerIntegration:
    """测试进度跟踪器的集成场景"""
    
    def test_complete_learning_flow(self, temp_progress_file: Path):
        """测试完整的学习流程"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        
        # 1. 开始学习模块1，完成项目
        tracker.mark_project_complete("module-01", "project-01")
        assert tracker.get_module_progress("module-01").status == "in_progress"
        
        # 2. 完成模块1
        tracker.mark_module_complete("module-01")
        assert tracker.get_module_progress("module-01").status == "completed"
        
        # 3. 开始学习模块2
        tracker.mark_project_complete("module-02", "project-02")
        
        # 4. 验证进度
        completed = tracker.get_completed_modules()
        assert "module-01" in completed
        assert "module-02" not in completed
        assert len(completed) == 1
    
    def test_multiple_projects_then_complete_module(self, temp_progress_file: Path):
        """测试完成多个项目后再完成模块"""
        tracker = ProgressTracker(storage_path=str(temp_progress_file))
        module_id = "module-01"
        
        # 完成多个项目
        tracker.mark_project_complete(module_id, "project-01")
        tracker.mark_project_complete(module_id, "project-02")
        tracker.mark_project_complete(module_id, "project-03")
        
        progress = tracker.get_module_progress(module_id)
        assert progress.status == "in_progress"
        assert len(progress.completed_projects) == 3
        
        # 完成模块
        tracker.mark_module_complete(module_id)
        
        progress = tracker.get_module_progress(module_id)
        assert progress.status == "completed"
        assert len(progress.completed_projects) == 3  # 项目记录保持不变
    
    def test_complete_workflow_with_persistence(self, temp_progress_file: Path):
        """测试包含持久化的完整工作流"""
        # 第一个会话：开始学习
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_project_complete("module-01", "project-01")
        tracker1.mark_module_complete("module-01")
        tracker1.save_progress()
        
        # 第二个会话：继续学习
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        tracker2.mark_project_complete("module-02", "project-02")
        tracker2.save_progress()
        
        # 第三个会话：验证进度
        tracker3 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker3.load_progress()
        
        assert tracker3.get_module_progress("module-01").status == "completed"
        assert tracker3.get_module_progress("module-02").status == "in_progress"
        assert tracker3.get_overall_progress(total_modules=5) == 20.0  # 1/5 * 100
    
    def test_error_recovery_workflow(self, temp_progress_file: Path):
        """测试错误恢复工作流"""
        # 1. 正常保存进度
        tracker1 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker1.mark_module_complete("module-01")
        tracker1.mark_project_complete("module-02", "project-01")
        tracker1.save_progress()
        
        # 2. 手动损坏数据文件
        with open(temp_progress_file, 'w') as f:
            f.write('{ corrupted data }')
        
        # 3. 尝试加载损坏的数据
        tracker2 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker2.load_progress()
        
        # 4. 验证系统恢复到初始状态
        assert tracker2.progress_data == {}
        
        # 5. 验证可以继续正常使用
        tracker2.mark_module_complete("module-03")
        tracker2.save_progress()
        
        # 6. 验证新数据可以正常加载
        tracker3 = ProgressTracker(storage_path=str(temp_progress_file))
        tracker3.load_progress()
        assert "module-03" in tracker3.progress_data
        assert tracker3.progress_data["module-03"].status == "completed"
