# Python测试完整指南

## 目录

1. [测试覆盖率工具使用](#测试覆盖率工具使用)
2. [TDD实践指导](#tdd实践指导)
3. [测试最佳实践](#测试最佳实践)
4. [常用测试工具](#常用测试工具)
5. [CI/CD集成](#cicd集成)

## 测试覆盖率工具使用

### 什么是测试覆盖率？

测试覆盖率是衡量测试质量的重要指标，表示代码被测试覆盖的程度。主要包括：

- **行覆盖率（Line Coverage）**：被执行的代码行数占总行数的百分比
- **分支覆盖率（Branch Coverage）**：被执行的分支数占总分支数的百分比
- **函数覆盖率（Function Coverage）**：被调用的函数数占总函数数的百分比

### 安装和配置

```bash
# 安装覆盖率工具
pip install pytest-cov coverage

# 或者单独安装
pip install coverage
```

### 使用pytest-cov

```bash
# 基本使用
pytest --cov=src tests/

# 生成HTML报告
pytest --cov=src --cov-report=html tests/

# 生成终端报告
pytest --cov=src --cov-report=term-missing tests/

# 设置覆盖率阈值
pytest --cov=src --cov-fail-under=80 tests/

# 排除特定文件
pytest --cov=src --cov-report=term --cov-report=html --ignore=tests/test_integration.py
```

### 配置文件设置

创建`.coveragerc`文件：

```ini
[run]
# 指定要测量覆盖率的源码目录
source = src

# 排除不需要测量的文件
omit = 
    */tests/*
    */venv/*
    */__pycache__/*
    */migrations/*
    manage.py
    setup.py

# 包含特定模式的文件
include = src/*

[report]
# 排除特定行（通过注释标记）
exclude_lines =
    pragma: no cover
    def __repr__
    raise AssertionError
    raise NotImplementedError
    if __name__ == .__main__.:
    if TYPE_CHECKING:

# 显示缺失的行号
show_missing = True

# 精确度
precision = 2

[html]
# HTML报告输出目录
directory = htmlcov

[xml]
# XML报告输出文件
output = coverage.xml
```

### 使用coverage命令

```bash
# 运行测试并收集覆盖率数据
coverage run -m pytest tests/

# 生成报告
coverage report

# 生成HTML报告
coverage html

# 生成XML报告（用于CI/CD）
coverage xml

# 查看特定文件的覆盖率
coverage report src/models.py

# 显示未覆盖的行
coverage report --show-missing
```

### 覆盖率报告解读

```
Name                 Stmts   Miss  Cover   Missing
--------------------------------------------------
src/__init__.py          0      0   100%
src/models.py           45      5    89%   23-25, 67, 89
src/utils.py            20      2    90%   15, 32
src/views.py            30      8    73%   12-15, 45-48
--------------------------------------------------
TOTAL                   95     15    84%
```

- **Stmts**: 总语句数
- **Miss**: 未覆盖的语句数
- **Cover**: 覆盖率百分比
- **Missing**: 未覆盖的行号

### 提高覆盖率的策略

1. **识别未覆盖的代码**
```python
# 使用pragma注释排除不需要测试的代码
def debug_function():  # pragma: no cover
    print("This is only for debugging")

# 或者排除整个分支
if __name__ == "__main__":  # pragma: no cover
    main()
```

2. **测试异常处理**
```python
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
```

3. **测试边界条件**
```python
@pytest.mark.parametrize("value,expected", [
    (0, "zero"),
    (1, "positive"),
    (-1, "negative"),
])
def test_classify_number(value, expected):
    assert classify_number(value) == expected
```

### 覆盖率目标设定

- **新项目**: 80%以上
- **遗留项目**: 逐步提升，每次增加5-10%
- **核心业务逻辑**: 90%以上
- **工具函数**: 95%以上

## TDD实践指导

### TDD基本流程

TDD（Test-Driven Development）遵循"红-绿-重构"循环：

1. **红（Red）**: 编写失败的测试
2. **绿（Green）**: 编写最少的代码使测试通过
3. **重构（Refactor）**: 改进代码质量

### TDD实践步骤

#### 步骤1：编写失败的测试

```python
def test_user_registration():
    """测试用户注册功能"""
    user_service = UserService()
    
    # 这个测试会失败，因为UserService还不存在
    result = user_service.register("alice", "alice@example.com", "password123")
    
    assert result.success is True
    assert result.user.username == "alice"
    assert result.user.email == "alice@example.com"
```

#### 步骤2：编写最少的代码

```python
class RegistrationResult:
    def __init__(self, success, user=None):
        self.success = success
        self.user = user

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

class UserService:
    def register(self, username, email, password):
        user = User(username, email)
        return RegistrationResult(success=True, user=user)
```

#### 步骤3：运行测试确保通过

```bash
pytest test_user_service.py::test_user_registration -v
```

#### 步骤4：添加更多测试用例

```python
def test_user_registration_duplicate_email():
    """测试重复邮箱注册"""
    user_service = UserService()
    
    # 第一次注册
    user_service.register("alice", "alice@example.com", "password123")
    
    # 第二次注册相同邮箱
    result = user_service.register("bob", "alice@example.com", "password456")
    
    assert result.success is False
    assert "邮箱已存在" in result.error
```

#### 步骤5：重构代码以通过新测试

```python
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

### TDD最佳实践

1. **小步前进**
   - 每次只添加一个小功能
   - 保持测试和代码的简单性

2. **测试先行**
   - 永远先写测试，再写实现
   - 确保测试失败后再写代码

3. **快速反馈**
   - 频繁运行测试
   - 使用自动化工具

4. **重构勇气**
   - 有测试保护，大胆重构
   - 持续改进代码质量

### TDD常见误区

1. **写太多测试**
   - 一次只写一个失败的测试
   - 避免过度设计

2. **跳过重构**
   - 重构是TDD的重要环节
   - 不要忽视代码质量

3. **测试过于复杂**
   - 保持测试简单明了
   - 一个测试只验证一个行为

### TDD工具推荐

```bash
# 自动运行测试
pip install pytest-watch
ptw tests/

# 测试覆盖率监控
pip install pytest-cov
pytest --cov=src --cov-report=term-missing

# 代码质量检查
pip install flake8 black
flake8 src/
black src/
```

## 测试最佳实践

### 1. 测试命名规范

```python
# 好的测试名称
def test_user_login_with_valid_credentials_returns_success():
    pass

def test_user_login_with_invalid_password_returns_error():
    pass

def test_calculate_discount_with_vip_user_applies_extra_discount():
    pass

# 不好的测试名称
def test_login():
    pass

def test_user():
    pass

def test_discount():
    pass
```

### 2. 测试结构（AAA模式）

```python
def test_user_registration():
    # Arrange - 准备测试数据
    user_service = UserService()
    username = "testuser"
    email = "test@example.com"
    password = "password123"
    
    # Act - 执行被测试的操作
    result = user_service.register(username, email, password)
    
    # Assert - 验证结果
    assert result.success is True
    assert result.user.username == username
    assert result.user.email == email
```

### 3. 使用Fixture管理测试数据

```python
@pytest.fixture
def user_service():
    """提供用户服务实例"""
    return UserService()

@pytest.fixture
def sample_user():
    """提供示例用户数据"""
    return {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123'
    }

def test_user_registration(user_service, sample_user):
    result = user_service.register(**sample_user)
    assert result.success is True
```

### 4. 参数化测试

```python
@pytest.mark.parametrize("username,email,password,expected", [
    ("alice", "alice@example.com", "pass123", True),
    ("bob", "bob@example.com", "pass456", True),
    ("", "invalid@example.com", "pass789", False),  # 空用户名
    ("charlie", "invalid-email", "pass000", False),  # 无效邮箱
])
def test_user_registration_validation(username, email, password, expected):
    user_service = UserService()
    result = user_service.register(username, email, password)
    assert result.success == expected
```

### 5. Mock和Stub的使用

```python
from unittest.mock import Mock, patch

def test_send_welcome_email():
    # 使用Mock模拟邮件服务
    mock_email_service = Mock()
    mock_email_service.send_email.return_value = True
    
    user_service = UserService(email_service=mock_email_service)
    user_service.register("alice", "alice@example.com", "pass123")
    
    # 验证邮件服务被调用
    mock_email_service.send_email.assert_called_once_with(
        "alice@example.com", "欢迎注册", mock.ANY
    )

@patch('user_service.EmailService')
def test_registration_with_email_failure(mock_email_class):
    # 模拟邮件发送失败
    mock_email_instance = Mock()
    mock_email_instance.send_email.side_effect = Exception("邮件服务不可用")
    mock_email_class.return_value = mock_email_instance
    
    user_service = UserService()
    result = user_service.register("alice", "alice@example.com", "pass123")
    
    # 即使邮件发送失败，注册也应该成功
    assert result.success is True
```

### 6. 异常测试

```python
def test_divide_by_zero_raises_exception():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

def test_invalid_user_data_raises_validation_error():
    with pytest.raises(ValidationError, match="用户名不能为空"):
        create_user("", "test@example.com")
```

### 7. 测试隔离

```python
class TestUserService:
    def setup_method(self):
        """每个测试方法前执行"""
        self.user_service = UserService()
        self.user_service.clear_all_users()
    
    def teardown_method(self):
        """每个测试方法后执行"""
        self.user_service.clear_all_users()
    
    def test_user_registration(self):
        # 测试代码
        pass
```

## 常用测试工具

### 1. pytest插件

```bash
# 安装常用插件
pip install pytest-cov pytest-mock pytest-xdist pytest-html

# 并行运行测试
pytest -n 4 tests/

# 生成HTML测试报告
pytest --html=report.html tests/

# 使用内置mock
def test_with_mocker(mocker):
    mock_service = mocker.patch('mymodule.ExternalService')
    # 测试代码
```

### 2. 测试数据生成

```bash
# 安装Faker生成测试数据
pip install faker

# 使用示例
from faker import Faker
fake = Faker('zh_CN')

@pytest.fixture
def fake_user():
    return {
        'name': fake.name(),
        'email': fake.email(),
        'phone': fake.phone_number(),
        'address': fake.address()
    }
```

### 3. 数据库测试

```bash
# 安装测试数据库工具
pip install pytest-postgresql pytest-mysql

# 使用示例
def test_user_creation(postgresql):
    conn = psycopg2.connect(**postgresql.dsn())
    # 数据库测试代码
```

### 4. API测试工具

```bash
# 安装HTTP测试工具
pip install httpx requests-mock

# 使用示例
import httpx
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_api_endpoint():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/users")
        assert response.status_code == 200
```

## CI/CD集成

### GitHub Actions配置

```yaml
# .github/workflows/test.yml
name: Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: [3.8, 3.9, '3.10', 3.11]

    steps:
    - uses: actions/checkout@v3
    
    - name: Set up Python ${{ matrix.python-version }}
      uses: actions/setup-python@v3
      with:
        python-version: ${{ matrix.python-version }}
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
        pip install pytest pytest-cov
    
    - name: Run tests
      run: |
        pytest --cov=src --cov-report=xml --cov-report=term-missing
    
    - name: Upload coverage to Codecov
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml
        flags: unittests
        name: codecov-umbrella
```

### GitLab CI配置

```yaml
# .gitlab-ci.yml
stages:
  - test
  - coverage

test:
  stage: test
  image: python:3.9
  before_script:
    - pip install -r requirements.txt
    - pip install pytest pytest-cov
  script:
    - pytest --cov=src --cov-report=xml --cov-report=term
  coverage: '/TOTAL.*\s+(\d+%)$/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage.xml

coverage:
  stage: coverage
  image: python:3.9
  script:
    - pip install coverage
    - coverage report
    - coverage html
  artifacts:
    paths:
      - htmlcov/
  only:
    - main
```

### 质量门禁设置

```bash
# 设置覆盖率阈值
pytest --cov=src --cov-fail-under=80

# 代码质量检查
flake8 src/ --max-line-length=88
black --check src/
isort --check-only src/

# 安全检查
bandit -r src/
safety check
```

### 测试报告集成

```python
# conftest.py - 自定义测试报告
import pytest

def pytest_html_report_title(report):
    report.title = "项目测试报告"

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([
        "<h2>测试环境信息</h2>",
        "<p>Python版本: 3.9</p>",
        "<p>测试时间: {}</p>".format(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    ])
```

### 性能测试集成

```bash
# 安装性能测试工具
pip install pytest-benchmark

# 使用示例
def test_function_performance(benchmark):
    result = benchmark(expensive_function, arg1, arg2)
    assert result == expected_value

# 运行性能测试
pytest --benchmark-only
```

## 总结

测试是软件开发的重要环节，通过：

1. **合理的测试覆盖率**：确保代码质量
2. **TDD实践**：提高设计质量
3. **最佳实践**：提高测试效率
4. **工具集成**：自动化测试流程
5. **CI/CD集成**：持续质量保证

可以构建高质量、可维护的软件系统。记住，测试不是负担，而是开发效率和代码质量的保障。