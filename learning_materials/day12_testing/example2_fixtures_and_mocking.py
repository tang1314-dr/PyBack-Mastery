"""
示例2：Fixtures和Mock使用

本示例展示：
- pytest fixture的使用
- 测试数据管理
- Mock和Patch的使用
- 数据库测试模拟

运行方式：
pytest example2_fixtures_and_mocking.py -v
"""

import pytest
import json
import tempfile
import os
from unittest.mock import Mock, patch, MagicMock
from datetime import datetime, timedelta


# 被测试的类和函数
class User:
    """用户类"""
    def __init__(self, username, email, age=None):
        self.username = username
        self.email = email
        self.age = age
        self.created_at = datetime.now()
        self.is_active = True
    
    def to_dict(self):
        """转换为字典"""
        return {
            'username': self.username,
            'email': self.email,
            'age': self.age,
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active
        }


class UserDatabase:
    """用户数据库类"""
    def __init__(self):
        self.users = {}
        self.next_id = 1
    
    def add_user(self, user):
        """添加用户"""
        user_id = self.next_id
        self.users[user_id] = user
        self.next_id += 1
        return user_id
    
    def get_user(self, user_id):
        """获取用户"""
        return self.users.get(user_id)
    
    def get_all_users(self):
        """获取所有用户"""
        return list(self.users.values())
    
    def delete_user(self, user_id):
        """删除用户"""
        if user_id in self.users:
            del self.users[user_id]
            return True
        return False


class EmailService:
    """邮件服务类"""
    def __init__(self, smtp_server="localhost", port=587):
        self.smtp_server = smtp_server
        self.port = port
    
    def send_email(self, to_email, subject, body):
        """发送邮件（实际实现会连接SMTP服务器）"""
        # 这里模拟发送邮件的过程
        if not to_email or "@" not in to_email:
            raise ValueError("无效的邮箱地址")
        
        # 模拟网络延迟
        import time
        time.sleep(0.1)
        
        return {
            'success': True,
            'message_id': f'msg_{datetime.now().timestamp()}',
            'to': to_email,
            'subject': subject
        }


class UserService:
    """用户服务类"""
    def __init__(self, database, email_service):
        self.database = database
        self.email_service = email_service
    
    def register_user(self, username, email, age=None):
        """注册用户"""
        # 检查用户名是否已存在
        existing_users = self.database.get_all_users()
        for user in existing_users:
            if user.username == username:
                raise ValueError("用户名已存在")
        
        # 创建用户
        user = User(username, email, age)
        user_id = self.database.add_user(user)
        
        # 发送欢迎邮件
        try:
            self.email_service.send_email(
                email,
                "欢迎注册",
                f"欢迎 {username}，您已成功注册！"
            )
        except Exception as e:
            # 邮件发送失败不影响注册
            print(f"邮件发送失败: {e}")
        
        return user_id
    
    def get_user_stats(self):
        """获取用户统计"""
        users = self.database.get_all_users()
        total_users = len(users)
        active_users = sum(1 for user in users if user.is_active)
        
        if total_users > 0:
            ages = [user.age for user in users if user.age is not None]
            avg_age = sum(ages) / len(ages) if ages else None
        else:
            avg_age = None
        
        return {
            'total_users': total_users,
            'active_users': active_users,
            'average_age': avg_age
        }


def save_data_to_file(data, filename):
    """保存数据到文件"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def load_data_from_file(filename):
    """从文件加载数据"""
    if not os.path.exists(filename):
        raise FileNotFoundError(f"文件不存在: {filename}")
    
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)


# Fixture定义
@pytest.fixture
def sample_user():
    """提供示例用户"""
    return User("testuser", "test@example.com", 25)


@pytest.fixture
def sample_users():
    """提供多个示例用户"""
    return [
        User("alice", "alice@example.com", 30),
        User("bob", "bob@example.com", 25),
        User("charlie", "charlie@example.com", 35)
    ]


@pytest.fixture
def user_database():
    """提供用户数据库实例"""
    return UserDatabase()


@pytest.fixture
def populated_database(user_database, sample_users):
    """提供填充了数据的数据库"""
    for user in sample_users:
        user_database.add_user(user)
    return user_database


@pytest.fixture
def mock_email_service():
    """提供模拟的邮件服务"""
    mock_service = Mock(spec=EmailService)
    mock_service.send_email.return_value = {
        'success': True,
        'message_id': 'test_msg_123',
        'to': 'test@example.com',
        'subject': 'Test Subject'
    }
    return mock_service


@pytest.fixture
def user_service(user_database, mock_email_service):
    """提供用户服务实例"""
    return UserService(user_database, mock_email_service)


@pytest.fixture
def temp_file():
    """提供临时文件"""
    # 创建临时文件
    fd, path = tempfile.mkstemp(suffix='.json')
    os.close(fd)  # 关闭文件描述符
    
    yield path
    
    # 清理：删除临时文件
    if os.path.exists(path):
        os.remove(path)


# 使用fixture的测试
def test_user_creation(sample_user):
    """测试用户创建"""
    assert sample_user.username == "testuser"
    assert sample_user.email == "test@example.com"
    assert sample_user.age == 25
    assert sample_user.is_active is True
    assert isinstance(sample_user.created_at, datetime)


def test_user_to_dict(sample_user):
    """测试用户转字典"""
    user_dict = sample_user.to_dict()
    
    assert user_dict['username'] == "testuser"
    assert user_dict['email'] == "test@example.com"
    assert user_dict['age'] == 25
    assert user_dict['is_active'] is True
    assert 'created_at' in user_dict


def test_database_add_user(user_database, sample_user):
    """测试数据库添加用户"""
    user_id = user_database.add_user(sample_user)
    
    assert user_id == 1
    assert user_database.get_user(user_id) == sample_user
    assert len(user_database.get_all_users()) == 1


def test_database_operations(populated_database):
    """测试数据库操作"""
    # 测试获取所有用户
    users = populated_database.get_all_users()
    assert len(users) == 3
    
    # 测试获取特定用户
    user = populated_database.get_user(1)
    assert user.username == "alice"
    
    # 测试删除用户
    success = populated_database.delete_user(1)
    assert success is True
    assert populated_database.get_user(1) is None
    assert len(populated_database.get_all_users()) == 2


def test_user_service_register(user_service):
    """测试用户注册"""
    user_id = user_service.register_user("newuser", "new@example.com", 28)
    
    assert user_id == 1
    user = user_service.database.get_user(user_id)
    assert user.username == "newuser"
    assert user.email == "new@example.com"
    assert user.age == 28
    
    # 验证邮件服务被调用
    user_service.email_service.send_email.assert_called_once_with(
        "new@example.com",
        "欢迎注册",
        "欢迎 newuser，您已成功注册！"
    )


def test_user_service_duplicate_username(user_service):
    """测试重复用户名注册"""
    # 先注册一个用户
    user_service.register_user("testuser", "test1@example.com")
    
    # 尝试注册相同用户名
    with pytest.raises(ValueError, match="用户名已存在"):
        user_service.register_user("testuser", "test2@example.com")


def test_user_service_stats(user_service, sample_users):
    """测试用户统计"""
    # 添加用户
    for user in sample_users:
        user_service.database.add_user(user)
    
    stats = user_service.get_user_stats()
    
    assert stats['total_users'] == 3
    assert stats['active_users'] == 3
    assert stats['average_age'] == 30  # (30 + 25 + 35) / 3


# Mock和Patch示例
def test_email_service_with_mock():
    """使用Mock测试邮件服务"""
    # 创建Mock对象
    mock_email_service = Mock(spec=EmailService)
    mock_email_service.send_email.return_value = {
        'success': True,
        'message_id': 'mock_msg_123'
    }
    
    # 使用Mock对象
    result = mock_email_service.send_email("test@example.com", "Test", "Body")
    
    assert result['success'] is True
    assert result['message_id'] == 'mock_msg_123'
    mock_email_service.send_email.assert_called_once_with(
        "test@example.com", "Test", "Body"
    )


@patch('example2_fixtures_and_mocking.EmailService')
def test_user_service_with_patch(mock_email_class):
    """使用Patch测试用户服务"""
    # 配置Mock
    mock_email_instance = Mock()
    mock_email_instance.send_email.return_value = {'success': True}
    mock_email_class.return_value = mock_email_instance
    
    # 创建服务
    database = UserDatabase()
    email_service = EmailService()  # 这实际上是Mock对象
    user_service = UserService(database, email_service)
    
    # 测试注册
    user_id = user_service.register_user("testuser", "test@example.com")
    
    assert user_id == 1
    mock_email_instance.send_email.assert_called_once()


def test_email_service_error_handling():
    """测试邮件服务错误处理"""
    mock_email_service = Mock(spec=EmailService)
    mock_email_service.send_email.side_effect = ValueError("无效的邮箱地址")
    
    database = UserDatabase()
    user_service = UserService(database, mock_email_service)
    
    # 即使邮件发送失败，用户注册也应该成功
    user_id = user_service.register_user("testuser", "invalid-email")
    
    assert user_id == 1
    user = database.get_user(user_id)
    assert user.username == "testuser"


# 文件操作测试
def test_save_and_load_data(temp_file):
    """测试文件保存和加载"""
    test_data = {
        'users': [
            {'name': 'Alice', 'age': 30},
            {'name': 'Bob', 'age': 25}
        ],
        'timestamp': datetime.now().isoformat()
    }
    
    # 保存数据
    save_data_to_file(test_data, temp_file)
    
    # 加载数据
    loaded_data = load_data_from_file(temp_file)
    
    assert loaded_data == test_data


def test_load_nonexistent_file():
    """测试加载不存在的文件"""
    with pytest.raises(FileNotFoundError, match="文件不存在"):
        load_data_from_file("nonexistent_file.json")


# 时间相关的测试
@patch('example2_fixtures_and_mocking.datetime')
def test_user_creation_time(mock_datetime):
    """测试用户创建时间"""
    # 设置固定时间
    fixed_time = datetime(2024, 1, 1, 12, 0, 0)
    mock_datetime.now.return_value = fixed_time
    
    user = User("testuser", "test@example.com")
    
    assert user.created_at == fixed_time
    mock_datetime.now.assert_called_once()


# 复杂Mock场景
def test_user_service_with_complex_mock():
    """复杂Mock场景测试"""
    # 创建数据库Mock
    mock_database = Mock(spec=UserDatabase)
    mock_database.get_all_users.return_value = []
    mock_database.add_user.return_value = 1
    
    # 创建邮件服务Mock
    mock_email_service = Mock(spec=EmailService)
    mock_email_service.send_email.return_value = {'success': True}
    
    # 创建用户服务
    user_service = UserService(mock_database, mock_email_service)
    
    # 测试注册
    user_id = user_service.register_user("testuser", "test@example.com", 25)
    
    # 验证调用
    assert user_id == 1
    mock_database.get_all_users.assert_called_once()
    mock_database.add_user.assert_called_once()
    mock_email_service.send_email.assert_called_once()
    
    # 验证传递给add_user的参数
    call_args = mock_database.add_user.call_args[0]
    user_arg = call_args[0]
    assert isinstance(user_arg, User)
    assert user_arg.username == "testuser"
    assert user_arg.email == "test@example.com"
    assert user_arg.age == 25


if __name__ == "__main__":
    pytest.main([__file__, "-v"])