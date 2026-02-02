"""待办事项管理器的测试文件"""

import pytest
import sys
from io import StringIO
from unittest.mock import patch

# 导入待测试的模块
import main

class TestTodoManager:
    """测试待办事项管理器"""
    
    def setup_method(self):
        """每个测试前重置任务列表"""
        main.tasks.clear()
    
    def test_add_task(self):
        """测试添加任务功能"""
        # 模拟用户输入
        with patch('builtins.input', return_value='学习Python'):
            main.add_task()
        
        assert len(main.tasks) == 1
        assert main.tasks[0]['content'] == '学习Python'
        assert main.tasks[0]['completed'] is False
    
    def test_add_empty_task(self):
        """测试添加空任务（应该被拒绝）"""
        with patch('builtins.input', return_value=''):
            with patch('builtins.print') as mock_print:
                main.add_task()
        
        assert len(main.tasks) == 0
        mock_print.assert_called_with("任务内容不能为空！")
    
    def test_show_tasks_empty(self):
        """测试显示空任务列表"""
        with patch('builtins.print') as mock_print:
            main.show_tasks()
        
        mock_print.assert_called_with("暂无任务。")
    
    def test_show_tasks_with_content(self):
        """测试显示有内容的任务列表"""
        # 添加测试任务
        main.tasks.append({'content': '学习Python', 'completed': False})
        main.tasks.append({'content': '写代码', 'completed': True})
        
        with patch('builtins.print') as mock_print:
            main.show_tasks()
        
        # 验证打印了正确的内容
        calls = mock_print.call_args_list
        assert any('学习Python' in str(call) for call in calls)
        assert any('写代码' in str(call) for call in calls)
        assert any('○' in str(call) for call in calls)  # 未完成标记
        assert any('✓' in str(call) for call in calls)  # 完成标记
    
    def test_complete_task(self):
        """测试标记任务完成"""
        # 添加测试任务
        main.tasks.append({'content': '学习Python', 'completed': False})
        
        with patch('builtins.input', return_value='1'):
            with patch('builtins.print') as mock_print:
                main.complete_task()
        
        assert main.tasks[0]['completed'] is True
        mock_print.assert_any_call("任务 '学习Python' 已标记为完成。")
    
    def test_complete_already_completed_task(self):
        """测试标记已完成的任务"""
        # 添加已完成的测试任务
        main.tasks.append({'content': '学习Python', 'completed': True})
        
        with patch('builtins.input', return_value='1'):
            with patch('builtins.print') as mock_print:
                main.complete_task()
        
        mock_print.assert_any_call("该任务已经完成了！")
    
    def test_delete_task(self):
        """测试删除任务"""
        # 添加测试任务
        main.tasks.append({'content': '学习Python', 'completed': False})
        
        with patch('builtins.input', return_value='1'):
            with patch('builtins.print') as mock_print:
                main.delete_task()
        
        assert len(main.tasks) == 0
        mock_print.assert_any_call("任务 '学习Python' 已删除。")
    
    def test_delete_invalid_index(self):
        """测试删除无效索引的任务"""
        # 添加测试任务
        main.tasks.append({'content': '学习Python', 'completed': False})
        
        with patch('builtins.input', return_value='999'):
            with patch('builtins.print') as mock_print:
                main.delete_task()
        
        assert len(main.tasks) == 1  # 任务应该还在
        mock_print.assert_any_call("无效的任务编号！")
    
    def test_delete_non_numeric_input(self):
        """测试删除任务时输入非数字"""
        # 添加测试任务
        main.tasks.append({'content': '学习Python', 'completed': False})
        
        with patch('builtins.input', return_value='abc'):
            with patch('builtins.print') as mock_print:
                main.delete_task()
        
        assert len(main.tasks) == 1  # 任务应该还在
        mock_print.assert_any_call("请输入有效的数字！")
    
    def test_operations_on_empty_list(self):
        """测试在空列表上执行操作"""
        with patch('builtins.print') as mock_print:
            main.delete_task()
        mock_print.assert_called_with("暂无任务可删除。")
        
        with patch('builtins.print') as mock_print:
            main.complete_task()
        mock_print.assert_called_with("暂无任务可标记。")

if __name__ == "__main__":
    pytest.main([__file__])