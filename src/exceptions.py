"""自定义异常类"""


class LearningPlanError(Exception):
    """学习计划系统的基础异常类"""
    
    def __init__(self, message: str):
        self.message = message
        super().__init__(self.message)
