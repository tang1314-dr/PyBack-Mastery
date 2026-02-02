# 第12天：Python测试基础

## 学习目标

通过本模块的学习，你将掌握：

1. **测试基础概念**：理解单元测试、集成测试的概念和重要性
2. **pytest框架**：掌握Python最流行的测试框架的使用
3. **API测试**：学会测试HTTP API接口
4. **测试覆盖率**：了解如何衡量和提高测试覆盖率
5. **TDD实践**：掌握测试驱动开发的基本流程

## 为什么需要测试？

测试是软件开发中不可或缺的一环，它帮助我们：

- **保证代码质量**：及早发现和修复bug
- **提高代码可维护性**：测试作为代码的"活文档"
- **支持重构**：有了测试保护，可以安全地重构代码
- **增强信心**：部署时更有信心，减少生产环境问题

## 测试类型

### 1. 单元测试（Unit Testing）
- 测试单个函数或方法
- 快速执行，独立性强
- 是测试金字塔的基础

### 2. 集成测试（Integration Testing）
- 测试多个组件之间的交互
- 验证系统各部分协同工作
- 包括API测试、数据库测试等

### 3. 端到端测试（E2E Testing）
- 测试完整的用户场景
- 从用户角度验证系统功能
- 执行较慢，但最接近真实使用

## pytest框架介绍

pytest是Python最受欢迎的测试框架，具有以下优势：

- **简单易用**：测试函数只需以`test_`开头
- **丰富的断言**：支持Python原生assert语句
- **强大的fixture系统**：灵活的测试数据管理
- **插件生态**：丰富的插件扩展功能
- **详细的测试报告**：清晰的失败信息

## 安装和基本使用

```bash
# 安装pytest
pip install pytest

# 安装常用插件
pip install pytest-cov pytest-mock httpx

# 运行测试
pytest                    # 运行所有测试
pytest test_example.py    # 运行指定文件
pytest -v                 # 详细输出
pytest -k "test_add"      # 运行匹配的测试
```

## 基本测试示例

```python
# calculator.py
def add(a, b):
    """加法函数"""
    return a + b

def divide(a, b):
    """除法函数"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

# test_calculator.py
import pytest
from calculator import add, divide

def test_add():
    """测试加法函数"""
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_divide():
    """测试除法函数"""
    assert divide(10, 2) == 5
    assert divide(7, 2) == 3.5

def test_divide_by_zero():
    """测试除零异常"""
    with pytest.raises(ValueError, match="除数不能为零"):
        divide(10, 0)
```

## Fixture系统

Fixture是pytest的核心特性，用于提供测试数据和环境：

```python
import pytest

@pytest.fixture
def sample_data():
    """提供测试数据"""
    return {
        'users': ['alice', 'bob', 'charlie'],
        'scores': [85, 92, 78]
    }

@pytest.fixture
def database_connection():
    """模拟数据库连接"""
    # 设置
    conn = create_test_database()
    yield conn
    # 清理
    conn.close()

def test_user_count(sample_data):
    """使用fixture的测试"""
    assert len(sample_data['users']) == 3

def test_average_score(sample_data):
    """计算平均分"""
    scores = sample_data['scores']
    average = sum(scores) / len(scores)
    assert average == 85
```

## 参数化测试

使用`@pytest.mark.parametrize`进行参数化测试：

```python
import pytest
from calculator import add

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, 1, 0),
    (10, -5, 5),
])
def test_add_parametrized(a, b, expected):
    """参数化测试加法函数"""
    assert add(a, b) == expected
```

## API测试

使用httpx或requests测试API接口：

```python
import pytest
import httpx
from fastapi.testclient import TestClient
from main import app

# 使用TestClient测试FastAPI应用
client = TestClient(app)

def test_get_users():
    """测试获取用户列表"""
    response = client.get("/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_user():
    """测试创建用户"""
    user_data = {
        "name": "测试用户",
        "email": "test@example.com"
    }
    response = client.post("/users", json=user_data)
    assert response.status_code == 201
    
    data = response.json()
    assert data["name"] == user_data["name"]
    assert data["email"] == user_data["email"]
    assert "id" in data

def test_get_user_not_found():
    """测试获取不存在的用户"""
    response = client.get("/users/999")
    assert response.status_code == 404

# 使用httpx测试外部API
@pytest.mark.asyncio
async def test_external_api():
    """测试外部API"""
    async with httpx.AsyncClient() as client:
        response = await client.get("https://api.example.com/data")
        assert response.status_code == 200
```

## 测试覆盖率

测试覆盖率衡量代码被测试覆盖的程度：

```bash
# 安装覆盖率工具
pip install pytest-cov

# 运行测试并生成覆盖率报告
pytest --cov=src --cov-report=html --cov-report=term

# 只显示未覆盖的行
pytest --cov=src --cov-report=term-missing

# 设置覆盖率阈值
pytest --cov=src --cov-fail-under=80
```

覆盖率配置文件（.coveragerc）：

```ini
[run]
source = src
omit = 
    */tests/*
    */venv/*
    */__pycache__/*

[report]
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
```

## Mock和Patch

使用mock模拟外部依赖：

```python
import pytest
from unittest.mock import Mock, patch
from email_service import EmailService, send_notification

def test_email_service():
    """测试邮件服务"""
    # 创建mock对象
    mock_smtp = Mock()
    mock_smtp.send_message.return_value = True
    
    service = EmailService(smtp_client=mock_smtp)
    result = service.send_email("test@example.com", "Hello", "Test message")
    
    assert result is True
    mock_smtp.send_message.assert_called_once()

@patch('email_service.smtplib.SMTP')
def test_send_notification(mock_smtp):
    """使用patch装饰器"""
    mock_smtp.return_value.send_message.return_value = True
    
    result = send_notification("user@example.com", "Welcome!")
    
    assert result is True
    mock_smtp.assert_called_once()
```

## 测试驱动开发（TDD）

TDD是一种开发方法论，遵循"红-绿-重构"循环：

### TDD流程

1. **红（Red）**：编写失败的测试
2. **绿（Green）**：编写最少的代码使测试通过
3. **重构（Refactor）**：改进代码质量，保持测试通过

### TDD示例：实现用户注册功能

```python
# 第1步：编写失败的测试
def test_user_registration():
    """测试用户注册"""
    user_service = UserService()
    
    result = user_service.register("alice", "alice@example.com", "password123")
    
    assert result.success is True
    assert result.user.username == "alice"
    assert result.user.email == "alice@example.com"

# 第2步：编写最少的代码使测试通过
class RegistrationResult:
    def __init__(self, success, user=None, error=None):
        self.success = success
        self.user = user
        self.error = error

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class UserService:
    def register(self, username, email, password):
        user = User(username, email)
        return RegistrationResult(success=True, user=user)

# 第3步：添加更多测试用例
def test_user_registration_duplicate_email():
    """测试重复邮箱注册"""
    user_service = UserService()
    
    # 第一次注册
    user_service.register("alice", "alice@example.com", "password123")
    
    # 第二次注册相同邮箱
    result = user_service.register("bob", "alice@example.com", "password456")
    
    assert result.success is False
    assert "邮箱已存在" in result.error

# 第4步：重构代码以通过新测试
class UserService:
    def __init__(self):
        self.users = {}
    
    def register(self, username, email, password):
        if email in self.users:
            return RegistrationResult(success=False, error="邮箱已存在")
        
        user = User(username, email)
        self.users[email] = user
        return RegistrationResult(success=True, user=user)
```

## 测试最佳实践

### 1. 测试命名
- 使用描述性的测试名称
- 说明测试的场景和期望结果
- 格式：`test_[功能]_[场景]_[期望结果]`

```python
def test_user_login_with_valid_credentials_returns_success():
    """测试有效凭据登录返回成功"""
    pass

def test_user_login_with_invalid_password_returns_error():
    """测试无效密码登录返回错误"""
    pass
```

### 2. 测试独立性
- 每个测试应该独立运行
- 不依赖其他测试的执行顺序
- 使用fixture提供干净的测试环境

### 3. 测试数据管理
- 使用fixture管理测试数据
- 避免硬编码测试数据
- 每个测试后清理数据

### 4. 断言清晰
- 一个测试只验证一个行为
- 使用清晰的断言消息
- 避免复杂的断言逻辑

```python
def test_calculate_discount():
    """测试折扣计算"""
    price = 100
    discount_rate = 0.1
    
    result = calculate_discount(price, discount_rate)
    
    assert result == 90, f"期望折扣后价格为90，实际为{result}"
```

## 常见测试场景

### 1. 异常测试
```python
def test_divide_by_zero_raises_exception():
    """测试除零异常"""
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

### 2. 文件操作测试
```python
def test_file_processing(tmp_path):
    """测试文件处理"""
    # 创建临时文件
    test_file = tmp_path / "test.txt"
    test_file.write_text("test content")
    
    result = process_file(str(test_file))
    
    assert result == "processed: test content"
```

### 3. 数据库测试
```python
@pytest.fixture
def test_db():
    """测试数据库fixture"""
    db = create_test_database()
    yield db
    db.cleanup()

def test_user_creation(test_db):
    """测试用户创建"""
    user = test_db.create_user("alice", "alice@example.com")
    
    assert user.id is not None
    assert user.username == "alice"
```

## 持续集成中的测试

在CI/CD流程中集成测试：

```yaml
# .github/workflows/test.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run tests
      run: |
        pytest --cov=src --cov-report=xml
    
    - name: Upload coverage
      uses: codecov/codecov-action@v2
```

## 总结

测试是现代软件开发的重要组成部分。通过本模块的学习，你应该掌握：

1. **pytest基础**：编写和运行测试
2. **测试类型**：单元测试、集成测试、API测试
3. **测试工具**：fixture、mock、参数化测试
4. **测试覆盖率**：衡量和提高测试质量
5. **TDD实践**：测试驱动的开发流程

记住，好的测试不仅能发现bug，更能提高代码质量，增强开发信心，是高质量软件的重要保障。

## 下一步

完成本模块的练习项目后，你将具备编写高质量测试的能力。在实际项目中，建议：

- 为核心业务逻辑编写充分的测试
- 保持测试覆盖率在80%以上
- 在CI/CD流程中集成自动化测试
- 定期重构和维护测试代码

继续学习更高级的测试技术，如性能测试、安全测试等，将进一步提升你的测试技能。