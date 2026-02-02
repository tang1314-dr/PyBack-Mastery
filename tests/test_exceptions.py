"""测试自定义异常类"""

import pytest
from src.exceptions import LearningPlanError


@pytest.mark.unit
class TestLearningPlanError:
    """测试LearningPlanError异常类"""
    
    def test_exception_creation(self):
        """测试创建异常"""
        error = LearningPlanError("测试错误消息")
        
        assert error.message == "测试错误消息"
        assert str(error) == "测试错误消息"
    
    def test_exception_can_be_raised(self):
        """测试异常可以被抛出和捕获"""
        with pytest.raises(LearningPlanError) as exc_info:
            raise LearningPlanError("这是一个测试错误")
        
        assert exc_info.value.message == "这是一个测试错误"
    
    def test_exception_is_exception_subclass(self):
        """测试异常是Exception的子类"""
        error = LearningPlanError("测试")
        
        assert isinstance(error, Exception)
        assert isinstance(error, LearningPlanError)
