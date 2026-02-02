"""
示例2：Fixtures和Mock使用

展示pytest的高级功能：
- fixture使用
- mock和patch
- 测试数据管理

运行方式：
pytest 02_fixtures_and_mocking.py -v
"""

import pytest
from unittest.mock import Mock, patch
from datetime import datetime


class EmailService:
    """邮件服务类"""
    def send_email(self, to, subject, body):
        # 模拟发送邮件
        return {"success": True, "message_id": "123"}


class UserService:
    """用户服务类"""
    def __init__(self, email_service):
        self.email_service = email_service
        self.users = {}
    
    def register_user(self, username, email):
        if username in self.users:
            raise ValueError("用户名已存在")
        
        user = {"username": username, "email": email, "created_at": datetime.now()}
        self.users[username] = user
        
        # 发送欢迎邮件
        self.email_service.send_email(
            email, 
            "欢迎注册", 
            f"欢迎 {username}！"
        )
        
        return user


# Fixtures
@pytest.fixture
def email_service():
    """邮件服务fixture"""
    return EmailService()


@pytest.fixture
def mock_email_service():
    """模拟邮件服务fixture"""
    mock = Mock(spec=EmailService)
    mock.send_email.return_value = {"success": True, "message_id": "test_123"}
    return mock


@pytest.fixture
def user_service(mock_email_service):
    """用户服务fixture"""
    return UserService(mock_email_service)


# 使用fixture的测试
def test_user_registration(user_service):
    """测试用户注册"""
    user = user_service.register_user("alice", "alice@example.com")
    
    assert user["username"] == "alice"
    assert user["email"] == "alice@example.com"
    assert "created_at" in user
    
    # 验证邮件服务被调用
    user_service.email_service.send_email.assert_called_once_with(
        "alice@example.com",
        "欢迎注册",
        "欢迎 alice！"
    )


def test_duplicate_username(user_service):
    """测试重复用户名"""
    user_service.register_user("alice", "alice@example.com")
    
    with pytest.raises(ValueError, match="用户名已存在"):
        user_service.register_user("alice", "alice2@example.com")


# 使用patch装饰器
@patch('02_fixtures_and_mocking.datetime')
def test_user_creation_time(mock_datetime, mock_email_service):
    """测试用户创建时间"""
    fixed_time = datetime(2024, 1, 1, 12, 0, 0)
    mock_datetime.now.return_value = fixed_time
    
    user_service = UserService(mock_email_service)
    user = user_service.register_user("alice", "alice@example.com")
    
    assert user["created_at"] == fixed_time


if __name__ == "__main__":
    pytest.main([__file__, "-v"])