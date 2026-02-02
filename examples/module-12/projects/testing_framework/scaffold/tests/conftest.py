"""
pytest配置文件和共享fixture

这个文件包含了测试中使用的共享fixture和配置
"""

import pytest
from datetime import datetime, timedelta


@pytest.fixture
def sample_task_data():
    """提供示例任务数据"""
    return {
        'title': '学习Python测试',
        'description': '完成pytest和TDD的学习',
        'priority': 'high',
        'due_date': datetime.now() + timedelta(days=7),
        'tags': ['学习', 'Python', '测试']
    }


@pytest.fixture
def multiple_tasks_data():
    """提供多个任务数据"""
    return [
        {
            'title': '任务1',
            'description': '第一个任务',
            'priority': 'high',
            'tags': ['工作']
        },
        {
            'title': '任务2', 
            'description': '第二个任务',
            'priority': 'medium',
            'tags': ['个人']
        },
        {
            'title': '任务3',
            'description': '第三个任务', 
            'priority': 'low',
            'tags': ['学习']
        }
    ]


# 你可以在这里添加更多的fixture
# 例如：
# @pytest.fixture
# def task_manager():
#     """提供任务管理器实例"""
#     # 在这里实现TaskManager后取消注释
#     # return TaskManager()
#     pass