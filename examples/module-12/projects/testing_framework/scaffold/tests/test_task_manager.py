"""
任务管理器测试

使用TDD方法开发任务管理器的测试用例
按照红-绿-重构的循环进行开发

开发步骤：
1. 编写失败的测试
2. 实现最小功能使测试通过
3. 重构代码
4. 重复以上步骤
"""

import pytest
from datetime import datetime, timedelta

# TODO: 在实现TaskManager后取消注释以下导入
# from src.task_manager import TaskManager
# from src.models import Task, TaskStatus, Priority
# from src.exceptions import TaskNotFoundError, InvalidTaskDataError


class TestTaskManagerTDD:
    """使用TDD方法测试任务管理器"""
    
    # 第1轮TDD：基本任务创建
    def test_create_task_manager(self):
        """测试创建任务管理器"""
        # TODO: 实现这个测试
        # 提示：
        # 1. 创建TaskManager实例
        # 2. 验证实例不为None
        # 3. 验证初始任务列表为空
        pass
    
    def test_add_task_basic(self):
        """测试添加基本任务"""
        # TODO: 实现这个测试
        # 提示：
        # 1. 创建TaskManager实例
        # 2. 添加一个基本任务
        # 3. 验证任务被正确添加
        # 4. 验证任务有正确的ID、标题等属性
        pass
    
    def test_add_task_with_details(self, sample_task_data):
        """测试添加详细任务"""
        # TODO: 实现这个测试
        # 提示：使用sample_task_data fixture
        pass
    
    def test_add_task_empty_title(self):
        """测试添加空标题任务应该失败"""
        # TODO: 实现这个测试
        # 提示：使用pytest.raises检查异常
        pass
    
    # 第2轮TDD：任务查询
    def test_get_task_by_id(self):
        """测试根据ID获取任务"""
        # TODO: 实现这个测试
        pass
    
    def test_get_nonexistent_task(self):
        """测试获取不存在的任务"""
        # TODO: 实现这个测试
        pass
    
    def test_get_all_tasks(self):
        """测试获取所有任务"""
        # TODO: 实现这个测试
        pass
    
    # 第3轮TDD：任务更新
    def test_update_task(self):
        """测试更新任务"""
        # TODO: 实现这个测试
        pass
    
    def test_update_nonexistent_task(self):
        """测试更新不存在的任务"""
        # TODO: 实现这个测试
        pass
    
    # 第4轮TDD：任务删除
    def test_delete_task(self):
        """测试删除任务"""
        # TODO: 实现这个测试
        pass
    
    def test_delete_nonexistent_task(self):
        """测试删除不存在的任务"""
        # TODO: 实现这个测试
        pass
    
    # 第5轮TDD：任务状态管理
    def test_complete_task(self):
        """测试完成任务"""
        # TODO: 实现这个测试
        pass
    
    def test_start_task(self):
        """测试开始任务"""
        # TODO: 实现这个测试
        pass
    
    def test_cancel_task(self):
        """测试取消任务"""
        # TODO: 实现这个测试
        pass
    
    # 第6轮TDD：任务查询和过滤
    def test_get_tasks_by_status(self):
        """测试根据状态获取任务"""
        # TODO: 实现这个测试
        pass
    
    def test_get_tasks_by_priority(self):
        """测试根据优先级获取任务"""
        # TODO: 实现这个测试
        pass
    
    # 第7轮TDD：任务搜索
    def test_search_tasks(self):
        """测试搜索任务"""
        # TODO: 实现这个测试
        pass
    
    def test_get_tasks_by_tag(self):
        """测试根据标签获取任务"""
        # TODO: 实现这个测试
        pass
    
    # 第8轮TDD：过期任务
    def test_get_overdue_tasks(self):
        """测试获取过期任务"""
        # TODO: 实现这个测试
        pass
    
    # 第9轮TDD：统计功能
    def test_get_statistics(self):
        """测试获取统计信息"""
        # TODO: 实现这个测试
        pass
    
    # 参数化测试示例
    @pytest.mark.parametrize("priority,expected_count", [
        ("high", 1),
        ("medium", 1), 
        ("low", 1),
        ("urgent", 0),
    ])
    def test_get_tasks_by_priority_parametrized(self, priority, expected_count):
        """参数化测试优先级查询"""
        # TODO: 实现这个参数化测试
        pass


# 集成测试
class TestTaskManagerIntegration:
    """任务管理器集成测试"""
    
    def test_complete_workflow(self):
        """测试完整工作流程"""
        # TODO: 实现完整的任务生命周期测试
        # 1. 创建任务
        # 2. 开始任务
        # 3. 更新任务
        # 4. 完成任务
        # 5. 验证统计信息
        pass
    
    def test_multiple_tasks_workflow(self, multiple_tasks_data):
        """测试多任务工作流程"""
        # TODO: 使用multiple_tasks_data实现多任务测试
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v"])