"""
任务管理系统的自定义异常类
"""


class TaskManagerError(Exception):
    """任务管理器基础异常"""
    pass


class TaskNotFoundError(TaskManagerError):
    """任务未找到异常"""
    pass


class InvalidTaskDataError(TaskManagerError):
    """无效任务数据异常"""
    pass


class TaskStatusError(TaskManagerError):
    """任务状态错误异常"""
    pass