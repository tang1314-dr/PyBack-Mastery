#!/usr/bin/env python3
"""
配置管理模块

管理应用的所有配置参数，支持环境变量和默认值。
"""

import os
from typing import List
from pathlib import Path

# 尝试加载python-dotenv
try:
    from dotenv import load_dotenv
    # 加载.env文件
    load_dotenv()
except ImportError:
    # 如果没有安装python-dotenv，使用简单的环境变量
    pass


class Settings:
    """应用设置类"""
    
    def __init__(self):
        # 应用基本配置
        self.app_name: str = os.getenv("APP_NAME", "部署配置系统")
        self.environment: str = os.getenv("ENVIRONMENT", "development")
        self.debug: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.host: str = os.getenv("HOST", "127.0.0.1")
        self.port: int = int(os.getenv("PORT", "8000"))
        
        # 数据库配置
        self.database_url: str = os.getenv(
            "DATABASE_URL", 
            "sqlite:///./app.db"
        )
        
        # Redis配置
        self.redis_url: str = os.getenv(
            "REDIS_URL", 
            "redis://localhost:6379"
        )
        
        # 安全配置
        self.secret_key: str = os.getenv(
            "SECRET_KEY", 
            "dev-secret-key-change-in-production"
        )
        
        # 日志配置
        self.log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()
        self.log_file: str = os.getenv("LOG_FILE", "")
        
        # API配置
        self.api_prefix: str = os.getenv("API_PREFIX", "/api/v1")
        
        # 外部服务配置
        self.api_key: str = os.getenv("API_KEY", "")
    
    def validate(self) -> List[str]:
        """验证配置参数"""
        errors = []
        
        # 验证必需的配置
        if self.secret_key == "dev-secret-key-change-in-production":
            errors.append("SECRET_KEY应该设置为安全的值")
        
        if self.port < 1 or self.port > 65535:
            errors.append("PORT必须在1-65535范围内")
        
        if not self.database_url:
            errors.append("DATABASE_URL不能为空")
        
        if self.log_level not in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]:
            errors.append("LOG_LEVEL必须是有效的日志级别")
        
        # 验证环境
        valid_environments = ["development", "testing", "staging", "production"]
        if self.environment not in valid_environments:
            errors.append(f"ENVIRONMENT必须是以下之一: {', '.join(valid_environments)}")
        
        return errors
    
    def is_development(self) -> bool:
        """检查是否为开发环境"""
        return self.environment == "development"
    
    def is_production(self) -> bool:
        """检查是否为生产环境"""
        return self.environment == "production"
    
    def get_database_config(self) -> dict:
        """获取数据库配置"""
        return {
            "url": self.database_url,
            "echo": self.debug,  # 在调试模式下显示SQL
        }
    
    def get_redis_config(self) -> dict:
        """获取Redis配置"""
        return {
            "url": self.redis_url,
            "decode_responses": True,
        }
    
    def display_config(self):
        """显示配置信息（隐藏敏感信息）"""
        print("=== 应用配置 ===")
        print(f"应用名称: {self.app_name}")
        print(f"环境: {self.environment}")
        print(f"调试模式: {self.debug}")
        print(f"主机: {self.host}")
        print(f"端口: {self.port}")
        print(f"日志级别: {self.log_level}")
        print(f"API前缀: {self.api_prefix}")
        print(f"数据库URL: {self._mask_sensitive(self.database_url)}")
        print(f"Redis URL: {self.redis_url}")
        print(f"Secret Key: {'***已设置***' if self.secret_key != 'dev-secret-key-change-in-production' else '使用默认值'}")
        print(f"API Key: {'***已设置***' if self.api_key else '未设置'}")
    
    def _mask_sensitive(self, value: str) -> str:
        """遮蔽敏感信息"""
        if "://" in value and "@" in value:
            # 数据库URL格式: protocol://user:password@host:port/database
            parts = value.split("://")
            if len(parts) == 2:
                protocol = parts[0]
                rest = parts[1]
                if "@" in rest:
                    auth_part, host_part = rest.split("@", 1)
                    return f"{protocol}://***:***@{host_part}"
        return value


# 创建全局设置实例
settings = Settings()


def load_config_from_file(config_file: str = ".env") -> bool:
    """从文件加载配置"""
    config_path = Path(config_file)
    
    if not config_path.exists():
        return False
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.strip()
                    value = value.strip().strip('"\'')
                    
                    # 只有在环境变量未设置时才设置
                    if key not in os.environ:
                        os.environ[key] = value
        
        # 重新创建设置实例
        global settings
        settings = Settings()
        return True
        
    except Exception as e:
        print(f"加载配置文件失败: {e}")
        return False


if __name__ == "__main__":
    # 测试配置
    print("配置管理模块测试")
    print("=" * 40)
    
    settings.display_config()
    
    # 验证配置
    errors = settings.validate()
    if errors:
        print("\n配置验证错误:")
        for error in errors:
            print(f"  ❌ {error}")
    else:
        print("\n✅ 配置验证通过")