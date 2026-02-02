#!/usr/bin/env python3
"""
环境变量配置管理示例

这个脚本演示了如何在Python应用中管理环境变量和配置，包括：
1. 使用python-dotenv加载.env文件
2. 使用Pydantic Settings管理配置
3. 不同环境的配置管理
4. 配置验证和默认值

运行方式：
python example3_environment_config.py
"""

import os
import sys
from pathlib import Path
from typing import Optional, List
from dataclasses import dataclass
import json


# 模拟pydantic的BaseSettings（如果没有安装pydantic）
class BaseSettings:
    """简化的设置基类"""
    
    def __init__(self, **kwargs):
        # 从环境变量和kwargs中加载配置
        for key, value in kwargs.items():
            setattr(self, key, value)
        
        # 从环境变量中加载配置
        for attr_name in dir(self):
            if not attr_name.startswith('_') and not callable(getattr(self, attr_name)):
                env_name = attr_name.upper()
                env_value = os.getenv(env_name)
                if env_value is not None:
                    # 简单的类型转换
                    current_value = getattr(self, attr_name)
                    if isinstance(current_value, bool):
                        setattr(self, attr_name, env_value.lower() in ('true', '1', 'yes', 'on'))
                    elif isinstance(current_value, int):
                        try:
                            setattr(self, attr_name, int(env_value))
                        except ValueError:
                            pass
                    elif isinstance(current_value, float):
                        try:
                            setattr(self, attr_name, float(env_value))
                        except ValueError:
                            pass
                    else:
                        setattr(self, attr_name, env_value)


class DotEnvLoader:
    """简化的.env文件加载器"""
    
    @staticmethod
    def load_dotenv(dotenv_path: str = ".env"):
        """加载.env文件"""
        env_path = Path(dotenv_path)
        if not env_path.exists():
            print(f"环境文件不存在: {dotenv_path}")
            return False
        
        print(f"加载环境文件: {dotenv_path}")
        
        with open(env_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                # 跳过空行和注释
                if not line or line.startswith('#'):
                    continue
                
                # 解析键值对
                if '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip()
                    
                    # 移除引号
                    if value.startswith('"') and value.endswith('"'):
                        value = value[1:-1]
                    elif value.startswith("'") and value.endswith("'"):
                        value = value[1:-1]
                    
                    # 设置环境变量（如果尚未设置）
                    if key not in os.environ:
                        os.environ[key] = value
                        print(f"  设置环境变量: {key}")
                else:
                    print(f"警告: 无法解析第{line_num}行: {line}")
        
        return True


class AppSettings(BaseSettings):
    """应用配置类"""
    
    def __init__(self):
        # 默认配置
        self.app_name = "Python Backend App"
        self.app_version = "1.0.0"
        self.debug = False
        self.host = "127.0.0.1"
        self.port = 8000
        
        # 数据库配置
        self.database_url = "sqlite:///./app.db"
        self.database_echo = False
        
        # 安全配置
        self.secret_key = "your-secret-key-change-this"
        self.access_token_expire_minutes = 30
        
        # Redis配置
        self.redis_url = "redis://localhost:6379"
        
        # 邮件配置
        self.smtp_server = ""
        self.smtp_port = 587
        self.smtp_username = ""
        self.smtp_password = ""
        
        # API配置
        self.api_v1_prefix = "/api/v1"
        self.cors_origins = ["http://localhost:3000"]
        
        # 日志配置
        self.log_level = "INFO"
        self.log_file = ""
        
        # 调用父类初始化
        super().__init__()
    
    def validate(self):
        """验证配置"""
        errors = []
        
        # 验证必需的配置
        if not self.secret_key or self.secret_key == "your-secret-key-change-this":
            errors.append("SECRET_KEY必须设置且不能使用默认值")
        
        if self.port < 1 or self.port > 65535:
            errors.append("PORT必须在1-65535范围内")
        
        if self.access_token_expire_minutes <= 0:
            errors.append("ACCESS_TOKEN_EXPIRE_MINUTES必须大于0")
        
        # 验证数据库URL格式
        if not self.database_url.startswith(('sqlite://', 'postgresql://', 'mysql://')):
            errors.append("DATABASE_URL格式不正确")
        
        return errors
    
    def to_dict(self):
        """转换为字典"""
        config_dict = {}
        for attr_name in dir(self):
            if not attr_name.startswith('_') and not callable(getattr(self, attr_name)):
                value = getattr(self, attr_name)
                # 隐藏敏感信息
                if 'password' in attr_name.lower() or 'secret' in attr_name.lower():
                    config_dict[attr_name] = "***HIDDEN***"
                else:
                    config_dict[attr_name] = value
        return config_dict


class ConfigManager:
    """配置管理器"""
    
    def __init__(self):
        self.settings = None
        self.env_files_loaded = []
    
    def load_config(self, env_file: str = None):
        """加载配置"""
        print("=== 加载应用配置 ===")
        
        # 加载环境文件
        if env_file:
            if DotEnvLoader.load_dotenv(env_file):
                self.env_files_loaded.append(env_file)
        else:
            # 尝试加载多个环境文件
            env_files = [".env.local", ".env", ".env.example"]
            for env_file in env_files:
                if Path(env_file).exists():
                    if DotEnvLoader.load_dotenv(env_file):
                        self.env_files_loaded.append(env_file)
                    break
        
        # 创建设置对象
        self.settings = AppSettings()
        
        # 验证配置
        errors = self.settings.validate()
        if errors:
            print("\n配置验证错误:")
            for error in errors:
                print(f"  ❌ {error}")
        else:
            print("✅ 配置验证通过")
        
        return self.settings
    
    def print_config_summary(self):
        """打印配置摘要"""
        if not self.settings:
            print("配置尚未加载")
            return
        
        print("\n=== 配置摘要 ===")
        
        config_dict = self.settings.to_dict()
        
        # 按类别组织配置
        categories = {
            "应用配置": ["app_name", "app_version", "debug", "host", "port"],
            "数据库配置": ["database_url", "database_echo"],
            "安全配置": ["secret_key", "access_token_expire_minutes"],
            "API配置": ["api_v1_prefix", "cors_origins"],
            "日志配置": ["log_level", "log_file"],
            "外部服务": ["redis_url", "smtp_server", "smtp_port"]
        }
        
        for category, keys in categories.items():
            print(f"\n{category}:")
            for key in keys:
                if key in config_dict:
                    value = config_dict[key]
                    if isinstance(value, list):
                        value = ", ".join(map(str, value))
                    print(f"  {key}: {value}")
        
        # 显示加载的环境文件
        if self.env_files_loaded:
            print(f"\n已加载的环境文件: {', '.join(self.env_files_loaded)}")
    
    def create_env_template(self):
        """创建.env模板文件"""
        template_content = """# 应用配置
APP_NAME=Python Backend App
APP_VERSION=1.0.0
DEBUG=false
HOST=127.0.0.1
PORT=8000

# 数据库配置
DATABASE_URL=sqlite:///./app.db
DATABASE_ECHO=false

# 安全配置（必须修改）
SECRET_KEY=your-secret-key-change-this-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Redis配置
REDIS_URL=redis://localhost:6379

# 邮件配置
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password

# API配置
API_V1_PREFIX=/api/v1
CORS_ORIGINS=["http://localhost:3000","http://localhost:8080"]

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
"""
        
        template_path = Path(".env.example")
        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        print(f"已创建环境变量模板: {template_path}")
        return template_path


def demonstrate_environment_specific_config():
    """演示不同环境的配置"""
    print("\n=== 不同环境配置示例 ===")
    
    environments = {
        "development": {
            "DEBUG": "true",
            "DATABASE_URL": "sqlite:///./dev.db",
            "LOG_LEVEL": "DEBUG",
            "CORS_ORIGINS": '["http://localhost:3000"]'
        },
        "staging": {
            "DEBUG": "false",
            "DATABASE_URL": "postgresql://user:pass@staging-db:5432/myapp",
            "LOG_LEVEL": "INFO",
            "CORS_ORIGINS": '["https://staging.myapp.com"]'
        },
        "production": {
            "DEBUG": "false",
            "DATABASE_URL": "postgresql://user:pass@prod-db:5432/myapp",
            "LOG_LEVEL": "WARNING",
            "CORS_ORIGINS": '["https://myapp.com"]'
        }
    }
    
    for env_name, config in environments.items():
        print(f"\n{env_name.upper()}环境配置:")
        for key, value in config.items():
            print(f"  {key}={value}")


def demonstrate_config_validation():
    """演示配置验证"""
    print("\n=== 配置验证示例 ===")
    
    # 测试无效配置
    test_configs = [
        {"SECRET_KEY": "your-secret-key-change-this", "description": "使用默认密钥"},
        {"PORT": "99999", "description": "端口号超出范围"},
        {"ACCESS_TOKEN_EXPIRE_MINUTES": "0", "description": "令牌过期时间无效"},
        {"DATABASE_URL": "invalid://url", "description": "数据库URL格式错误"}
    ]
    
    for test_config in test_configs:
        print(f"\n测试: {test_config['description']}")
        
        # 临时设置环境变量
        original_values = {}
        for key, value in test_config.items():
            if key != 'description':
                original_values[key] = os.environ.get(key)
                os.environ[key] = value
        
        # 创建设置并验证
        settings = AppSettings()
        errors = settings.validate()
        
        if errors:
            print(f"  ❌ 验证失败: {errors[0]}")
        else:
            print("  ✅ 验证通过")
        
        # 恢复原始环境变量
        for key, original_value in original_values.items():
            if original_value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = original_value


def main():
    """主函数"""
    print("Python环境变量配置管理示例")
    print("=" * 50)
    
    # 创建配置管理器
    config_manager = ConfigManager()
    
    # 创建环境变量模板
    config_manager.create_env_template()
    
    # 加载配置
    settings = config_manager.load_config()
    
    # 打印配置摘要
    config_manager.print_config_summary()
    
    # 演示不同环境配置
    demonstrate_environment_specific_config()
    
    # 演示配置验证
    demonstrate_config_validation()
    
    print("\n=== 环境变量管理最佳实践 ===")
    best_practices = [
        "1. 使用.env文件管理本地开发配置",
        "2. 将.env文件添加到.gitignore中",
        "3. 提供.env.example作为模板",
        "4. 为不同环境使用不同的配置文件",
        "5. 验证必需的环境变量",
        "6. 为配置项提供合理的默认值",
        "7. 使用类型安全的配置管理",
        "8. 在生产环境中使用系统环境变量",
        "9. 敏感信息不要硬编码在代码中",
        "10. 使用配置管理工具（如Vault）管理密钥"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print("\n示例运行完成！")


if __name__ == "__main__":
    main()