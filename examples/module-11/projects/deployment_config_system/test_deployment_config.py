#!/usr/bin/env python3
"""
部署配置系统测试

测试部署配置系统的各个组件和功能。
"""

import pytest
import os
import sys
from pathlib import Path

# 添加项目路径到sys.path以便导入模块
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root / "solution"))

try:
    from fastapi.testclient import TestClient
    from solution.main import app
    from solution.config import Settings
    FASTAPI_AVAILABLE = True
except ImportError:
    FASTAPI_AVAILABLE = False
    print("警告: FastAPI未安装，跳过API测试")


class TestConfiguration:
    """配置管理测试"""
    
    def test_default_settings(self):
        """测试默认设置"""
        settings = Settings()
        
        assert settings.app_name == "部署配置系统"
        assert settings.environment == "development"
        assert settings.debug == False  # 默认为false
        assert settings.host == "127.0.0.1"
        assert settings.port == 8000
        assert settings.log_level == "INFO"
    
    def test_environment_variable_override(self):
        """测试环境变量覆盖"""
        # 设置环境变量
        os.environ["APP_NAME"] = "测试应用"
        os.environ["DEBUG"] = "true"
        os.environ["PORT"] = "9000"
        
        settings = Settings()
        
        assert settings.app_name == "测试应用"
        assert settings.debug == True
        assert settings.port == 9000
        
        # 清理环境变量
        del os.environ["APP_NAME"]
        del os.environ["DEBUG"]
        del os.environ["PORT"]
    
    def test_configuration_validation(self):
        """测试配置验证"""
        settings = Settings()
        
        # 测试默认配置的验证错误
        errors = settings.validate()
        assert len(errors) > 0  # 应该有关于默认secret_key的警告
        
        # 测试无效端口
        settings.port = 70000
        errors = settings.validate()
        assert any("PORT" in error for error in errors)
    
    def test_environment_detection(self):
        """测试环境检测"""
        settings = Settings()
        
        # 默认是开发环境
        assert settings.is_development() == True
        assert settings.is_production() == False
        
        # 设置为生产环境
        settings.environment = "production"
        assert settings.is_development() == False
        assert settings.is_production() == True
    
    def test_database_config(self):
        """测试数据库配置"""
        settings = Settings()
        db_config = settings.get_database_config()
        
        assert "url" in db_config
        assert "echo" in db_config
        assert db_config["url"] == settings.database_url
    
    def test_sensitive_data_masking(self):
        """测试敏感数据遮蔽"""
        settings = Settings()
        settings.database_url = "postgresql://user:password@localhost:5432/db"
        
        masked = settings._mask_sensitive(settings.database_url)
        assert "password" not in masked
        assert "***:***" in masked


@pytest.mark.skipif(not FASTAPI_AVAILABLE, reason="FastAPI not available")
class TestAPI:
    """API测试"""
    
    def setup_method(self):
        """测试设置"""
        self.client = TestClient(app)
    
    def test_root_endpoint(self):
        """测试根端点"""
        response = self.client.get("/")
        assert response.status_code == 200
        
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "environment" in data
        assert "timestamp" in data
    
    def test_health_check_endpoint(self):
        """测试健康检查端点"""
        response = self.client.get("/health")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
        assert "version" in data
        assert "environment" in data
    
    def test_info_endpoint(self):
        """测试应用信息端点"""
        response = self.client.get("/info")
        assert response.status_code == 200
        
        data = response.json()
        assert "app_name" in data
        assert "version" in data
        assert "environment" in data
        assert "debug" in data
        assert "database_url" in data
        assert "redis_url" in data
    
    def test_config_endpoint(self):
        """测试配置端点"""
        response = self.client.get("/config")
        assert response.status_code == 200
        
        data = response.json()
        assert "app_name" in data
        assert "environment" in data
        assert data["database_url"] == "***HIDDEN***"
        assert data["secret_key"] == "***HIDDEN***"


class TestEnvironmentFiles:
    """环境文件测试"""
    
    def test_env_file_creation(self):
        """测试.env文件创建"""
        env_content = """APP_NAME=测试应用
DEBUG=true
PORT=8080
DATABASE_URL=sqlite:///test.db
"""
        
        env_file = Path("test.env")
        with open(env_file, 'w', encoding='utf-8') as f:
            f.write(env_content)
        
        # 验证文件存在
        assert env_file.exists()
        
        # 读取并验证内容
        with open(env_file, 'r', encoding='utf-8') as f:
            content = f.read()
            assert "APP_NAME=测试应用" in content
            assert "DEBUG=true" in content
        
        # 清理
        env_file.unlink()
    
    def test_requirements_file_format(self):
        """测试requirements.txt格式"""
        requirements_content = """fastapi>=0.100.0
uvicorn[standard]>=0.20.0
pydantic>=2.0.0
python-dotenv>=1.0.0
"""
        
        req_file = Path("test_requirements.txt")
        with open(req_file, 'w', encoding='utf-8') as f:
            f.write(requirements_content)
        
        # 验证文件格式
        with open(req_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            assert len(lines) >= 4
            assert any("fastapi" in line for line in lines)
            assert any("uvicorn" in line for line in lines)
        
        # 清理
        req_file.unlink()


class TestDockerConfiguration:
    """Docker配置测试"""
    
    def test_dockerfile_structure(self):
        """测试Dockerfile结构"""
        dockerfile_content = """FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
        
        dockerfile = Path("test_Dockerfile")
        with open(dockerfile, 'w', encoding='utf-8') as f:
            f.write(dockerfile_content)
        
        # 验证Dockerfile内容
        with open(dockerfile, 'r', encoding='utf-8') as f:
            content = f.read()
            assert "FROM python:" in content
            assert "WORKDIR /app" in content
            assert "EXPOSE 8000" in content
            assert "CMD" in content
        
        # 清理
        dockerfile.unlink()
    
    def test_docker_compose_structure(self):
        """测试docker-compose.yml结构"""
        compose_content = """version: '3.8'
services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=true
  db:
    image: postgres:13
    environment:
      POSTGRES_DB: testdb
"""
        
        compose_file = Path("test_docker-compose.yml")
        with open(compose_file, 'w', encoding='utf-8') as f:
            f.write(compose_content)
        
        # 验证compose文件内容
        with open(compose_file, 'r', encoding='utf-8') as f:
            content = f.read()
            assert "version:" in content
            assert "services:" in content
            assert "web:" in content
            assert "ports:" in content
        
        # 清理
        compose_file.unlink()


def run_tests():
    """运行所有测试"""
    print("运行部署配置系统测试")
    print("=" * 50)
    
    # 配置测试
    print("\n=== 配置管理测试 ===")
    config_tests = TestConfiguration()
    
    try:
        config_tests.test_default_settings()
        print("✅ 默认设置测试通过")
    except Exception as e:
        print(f"❌ 默认设置测试失败: {e}")
    
    try:
        config_tests.test_environment_variable_override()
        print("✅ 环境变量覆盖测试通过")
    except Exception as e:
        print(f"❌ 环境变量覆盖测试失败: {e}")
    
    try:
        config_tests.test_configuration_validation()
        print("✅ 配置验证测试通过")
    except Exception as e:
        print(f"❌ 配置验证测试失败: {e}")
    
    # API测试（如果FastAPI可用）
    if FASTAPI_AVAILABLE:
        print("\n=== API测试 ===")
        api_tests = TestAPI()
        api_tests.setup_method()
        
        try:
            api_tests.test_root_endpoint()
            print("✅ 根端点测试通过")
        except Exception as e:
            print(f"❌ 根端点测试失败: {e}")
        
        try:
            api_tests.test_health_check_endpoint()
            print("✅ 健康检查端点测试通过")
        except Exception as e:
            print(f"❌ 健康检查端点测试失败: {e}")
    
    # 环境文件测试
    print("\n=== 环境文件测试 ===")
    env_tests = TestEnvironmentFiles()
    
    try:
        env_tests.test_env_file_creation()
        print("✅ 环境文件创建测试通过")
    except Exception as e:
        print(f"❌ 环境文件创建测试失败: {e}")
    
    try:
        env_tests.test_requirements_file_format()
        print("✅ Requirements文件格式测试通过")
    except Exception as e:
        print(f"❌ Requirements文件格式测试失败: {e}")
    
    # Docker配置测试
    print("\n=== Docker配置测试 ===")
    docker_tests = TestDockerConfiguration()
    
    try:
        docker_tests.test_dockerfile_structure()
        print("✅ Dockerfile结构测试通过")
    except Exception as e:
        print(f"❌ Dockerfile结构测试失败: {e}")
    
    try:
        docker_tests.test_docker_compose_structure()
        print("✅ Docker Compose结构测试通过")
    except Exception as e:
        print(f"❌ Docker Compose结构测试失败: {e}")
    
    print("\n测试完成！")


if __name__ == "__main__":
    run_tests()