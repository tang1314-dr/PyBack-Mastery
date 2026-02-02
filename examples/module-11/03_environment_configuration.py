#!/usr/bin/env python3
"""
环境变量配置示例

演示如何使用环境变量管理应用配置。
"""

import os
from pathlib import Path
from typing import Optional


class AppConfig:
    """应用配置类"""
    
    def __init__(self):
        # 应用基本配置
        self.app_name = os.getenv("APP_NAME", "Demo App")
        self.debug = os.getenv("DEBUG", "false").lower() == "true"
        self.host = os.getenv("HOST", "127.0.0.1")
        self.port = int(os.getenv("PORT", "8000"))
        
        # 数据库配置
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./app.db")
        
        # 安全配置
        self.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")
        
        # 外部服务配置
        self.redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
        self.api_key = os.getenv("API_KEY", "")
    
    def validate(self) -> list:
        """验证配置"""
        errors = []
        
        if self.secret_key == "dev-secret-key":
            errors.append("SECRET_KEY应该设置为安全的值")
        
        if self.port < 1 or self.port > 65535:
            errors.append("PORT必须在1-65535范围内")
        
        if not self.database_url:
            errors.append("DATABASE_URL不能为空")
        
        return errors
    
    def display(self):
        """显示配置信息"""
        print("=== 应用配置 ===")
        print(f"应用名称: {self.app_name}")
        print(f"调试模式: {self.debug}")
        print(f"主机地址: {self.host}")
        print(f"端口: {self.port}")
        print(f"数据库URL: {self.database_url}")
        print(f"Secret Key: {'***已设置***' if self.secret_key != 'dev-secret-key' else '使用默认值'}")
        print(f"Redis URL: {self.redis_url}")
        print(f"API Key: {'***已设置***' if self.api_key else '未设置'}")


def load_env_file(env_file: str = ".env"):
    """简单的.env文件加载器"""
    env_path = Path(env_file)
    
    if not env_path.exists():
        print(f"环境文件不存在: {env_file}")
        return False
    
    print(f"加载环境文件: {env_file}")
    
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
                if (value.startswith('"') and value.endswith('"')) or \
                   (value.startswith("'") and value.endswith("'")):
                    value = value[1:-1]
                
                # 只有在环境变量未设置时才设置
                if key not in os.environ:
                    os.environ[key] = value
                    print(f"  设置: {key}")
    
    return True


def create_env_example():
    """创建.env示例文件"""
    print("=== 创建.env示例文件 ===")
    
    env_content = """# 应用配置
APP_NAME=My Backend App
DEBUG=true
HOST=127.0.0.1
PORT=8000

# 数据库配置
DATABASE_URL=sqlite:///./app.db

# 安全配置
SECRET_KEY=your-secret-key-here

# 外部服务
REDIS_URL=redis://localhost:6379
API_KEY=your-api-key-here
"""
    
    env_file = Path(".env.example")
    with open(env_file, 'w', encoding='utf-8') as f:
        f.write(env_content)
    
    print(f"✅ 创建文件: {env_file}")
    return env_file


def demonstrate_environment_specific_config():
    """演示不同环境的配置"""
    print("\n=== 不同环境配置示例 ===")
    
    environments = {
        "development": {
            "DEBUG": "true",
            "DATABASE_URL": "sqlite:///./dev.db",
            "LOG_LEVEL": "DEBUG"
        },
        "staging": {
            "DEBUG": "false",
            "DATABASE_URL": "postgresql://user:pass@staging-db:5432/app",
            "LOG_LEVEL": "INFO"
        },
        "production": {
            "DEBUG": "false",
            "DATABASE_URL": "postgresql://user:pass@prod-db:5432/app",
            "LOG_LEVEL": "WARNING"
        }
    }
    
    for env_name, config in environments.items():
        print(f"\n{env_name.upper()}环境:")
        for key, value in config.items():
            print(f"  {key}={value}")


def show_current_environment():
    """显示当前环境变量"""
    print("\n=== 当前环境变量 ===")
    
    # 显示一些常见的环境变量
    common_vars = [
        'PATH', 'HOME', 'USER', 'SHELL',
        'VIRTUAL_ENV', 'PYTHONPATH',
        'APP_NAME', 'DEBUG', 'DATABASE_URL'
    ]
    
    for var in common_vars:
        value = os.environ.get(var)
        if value:
            # 对于PATH这样的长变量，只显示前100个字符
            display_value = value[:100] + "..." if len(value) > 100 else value
            print(f"  {var}: {display_value}")
        else:
            print(f"  {var}: 未设置")


def main():
    """主函数"""
    print("环境变量配置管理示例")
    print("=" * 40)
    
    # 创建.env示例文件
    create_env_example()
    
    # 尝试加载.env文件
    load_env_file(".env.example")
    
    # 显示当前环境变量
    show_current_environment()
    
    # 创建并显示应用配置
    print("\n" + "=" * 40)
    config = AppConfig()
    config.display()
    
    # 验证配置
    errors = config.validate()
    if errors:
        print("\n配置验证错误:")
        for error in errors:
            print(f"  ❌ {error}")
    else:
        print("\n✅ 配置验证通过")
    
    # 演示不同环境配置
    demonstrate_environment_specific_config()
    
    print("\n环境变量管理最佳实践:")
    print("1. 使用.env文件管理本地开发配置")
    print("2. 将.env文件添加到.gitignore")
    print("3. 提供.env.example作为模板")
    print("4. 为不同环境使用不同配置")
    print("5. 验证必需的环境变量")
    print("6. 敏感信息不要硬编码")


if __name__ == "__main__":
    main()