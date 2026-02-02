#!/usr/bin/env python3
"""
项目部署配置实践项目

这个项目要求你为一个Python后端应用创建完整的部署配置，包括：
1. 虚拟环境设置
2. 依赖管理
3. 环境变量配置
4. Docker容器化
5. 日志记录配置

项目目标：
- 创建一个可部署的Python后端应用
- 配置开发和生产环境
- 实现容器化部署
- 设置监控和日志记录

运行方式：
python project_deployment_setup.py
"""

import os
import sys
import json
import subprocess
from pathlib import Path
from typing import Dict, List, Optional


class DeploymentSetupProject:
    """部署配置项目类"""
    
    def __init__(self):
        self.project_name = "backend-deployment-demo"
        self.project_dir = Path(self.project_name)
        self.created_files = []
    
    def create_project_structure(self):
        """创建项目结构"""
        print("=== 创建项目结构 ===")
        
        # 创建目录结构
        directories = [
            self.project_dir,
            self.project_dir / "src",
            self.project_dir / "tests",
            self.project_dir / "docker",
            self.project_dir / "config",
            self.project_dir / "logs",
            self.project_dir / "scripts"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            print(f"  创建目录: {directory}")
        
        return True
    
    def create_application_code(self):
        """创建应用代码"""
        print("\n=== 创建应用代码 ===")
        
        # 创建主应用文件
        main_app_code = '''"""
简单的FastAPI应用示例
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
import os
from datetime import datetime

# 配置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="部署演示API",
    description="用于演示部署配置的简单API",
    version="1.0.0"
)

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str

@app.get("/")
async def root():
    return {"message": "Hello World", "environment": os.getenv("ENVIRONMENT", "development")}

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """健康检查端点"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        version="1.0.0"
    )

@app.get("/info")
async def app_info():
    """应用信息端点"""
    return {
        "app_name": os.getenv("APP_NAME", "Backend Demo"),
        "environment": os.getenv("ENVIRONMENT", "development"),
        "debug": os.getenv("DEBUG", "false").lower() == "true",
        "database_url": os.getenv("DATABASE_URL", "sqlite:///./app.db")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
'''
        
        main_file = self.project_dir / "src" / "main.py"
        with open(main_file, 'w', encoding='utf-8') as f:
            f.write(main_app_code)
        
        self.created_files.append(main_file)
        print(f"  创建文件: {main_file}")
        
        return True
    
    def create_requirements_files(self):
        """创建依赖文件"""
        print("\n=== 创建依赖文件 ===")
        
        # requirements.txt
        requirements_content = """fastapi>=0.100.0
uvicorn[standard]>=0.20.0
pydantic>=2.0.0
python-dotenv>=1.0.0
sqlalchemy>=2.0.0
psycopg2-binary>=2.9.0
redis>=4.0.0
"""
        
        requirements_file = self.project_dir / "requirements.txt"
        with open(requirements_file, 'w', encoding='utf-8') as f:
            f.write(requirements_content)
        
        self.created_files.append(requirements_file)
        print(f"  创建文件: {requirements_file}")
        
        # requirements-dev.txt
        dev_requirements_content = """pytest>=7.0.0
pytest-cov>=4.0.0
black>=22.0.0
flake8>=5.0.0
mypy>=1.0.0
httpx>=0.24.0
"""
        
        dev_requirements_file = self.project_dir / "requirements-dev.txt"
        with open(dev_requirements_file, 'w', encoding='utf-8') as f:
            f.write(dev_requirements_content)
        
        self.created_files.append(dev_requirements_file)
        print(f"  创建文件: {dev_requirements_file}")
        
        return True
    
    def create_environment_files(self):
        """创建环境配置文件"""
        print("\n=== 创建环境配置文件 ===")
        
        # .env.example
        env_example_content = """# 应用配置
APP_NAME=Backend Deployment Demo
ENVIRONMENT=development
DEBUG=true
HOST=127.0.0.1
PORT=8000

# 数据库配置
DATABASE_URL=sqlite:///./app.db

# Redis配置
REDIS_URL=redis://localhost:6379

# 安全配置
SECRET_KEY=your-secret-key-change-this

# 日志配置
LOG_LEVEL=INFO
LOG_FILE=logs/app.log
"""
        
        env_example_file = self.project_dir / ".env.example"
        with open(env_example_file, 'w', encoding='utf-8') as f:
            f.write(env_example_content)
        
        self.created_files.append(env_example_file)
        print(f"  创建文件: {env_example_file}")
        
        # config.py
        config_code = '''"""
应用配置管理
"""
import os
from typing import Optional

class Settings:
    """应用设置类"""
    
    def __init__(self):
        self.app_name: str = os.getenv("APP_NAME", "Backend Demo")
        self.environment: str = os.getenv("ENVIRONMENT", "development")
        self.debug: bool = os.getenv("DEBUG", "false").lower() == "true"
        self.host: str = os.getenv("HOST", "127.0.0.1")
        self.port: int = int(os.getenv("PORT", "8000"))
        
        # 数据库配置
        self.database_url: str = os.getenv("DATABASE_URL", "sqlite:///./app.db")
        
        # Redis配置
        self.redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379")
        
        # 安全配置
        self.secret_key: str = os.getenv("SECRET_KEY", "dev-secret-key")
        
        # 日志配置
        self.log_level: str = os.getenv("LOG_LEVEL", "INFO")
        self.log_file: Optional[str] = os.getenv("LOG_FILE")

settings = Settings()
'''
        
        config_file = self.project_dir / "config" / "settings.py"
        with open(config_file, 'w', encoding='utf-8') as f:
            f.write(config_code)
        
        self.created_files.append(config_file)
        print(f"  创建文件: {config_file}")
        
        return True
    
    def create_docker_files(self):
        """创建Docker配置文件"""
        print("\n=== 创建Docker配置文件 ===")
        
        # Dockerfile
        dockerfile_content = '''FROM python:3.9-slim

WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1

# 安装系统依赖
RUN apt-get update \\
    && apt-get install -y --no-install-recommends curl \\
    && rm -rf /var/lib/apt/lists/*

# 复制并安装Python依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建非root用户
RUN useradd --create-home --shell /bin/bash app \\
    && chown -R app:app /app
USER app

# 暴露端口
EXPOSE 8000

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:8000/health || exit 1

# 启动命令
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
'''
        
        dockerfile = self.project_dir / "Dockerfile"
        with open(dockerfile, 'w', encoding='utf-8') as f:
            f.write(dockerfile_content)
        
        self.created_files.append(dockerfile)
        print(f"  创建文件: {dockerfile}")
        
        # docker-compose.yml
        compose_content = '''version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - ENVIRONMENT=development
      - DEBUG=true
      - DATABASE_URL=postgresql://postgres:password@db:5432/demo
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - ./logs:/app/logs

  db:
    image: postgres:13-alpine
    environment:
      POSTGRES_DB: demo
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"

volumes:
  postgres_data:
'''
        
        compose_file = self.project_dir / "docker-compose.yml"
        with open(compose_file, 'w', encoding='utf-8') as f:
            f.write(compose_content)
        
        self.created_files.append(compose_file)
        print(f"  创建文件: {compose_file}")
        
        # .dockerignore
        dockerignore_content = '''__pycache__/
*.py[cod]
*$py.class
.git/
.gitignore
README.md
.env
.env.local
venv/
.venv/
logs/
.pytest_cache/
.coverage
'''
        
        dockerignore_file = self.project_dir / ".dockerignore"
        with open(dockerignore_file, 'w', encoding='utf-8') as f:
            f.write(dockerignore_content)
        
        self.created_files.append(dockerignore_file)
        print(f"  创建文件: {dockerignore_file}")
        
        return True
    
    def create_scripts(self):
        """创建部署脚本"""
        print("\n=== 创建部署脚本 ===")
        
        # setup.sh
        setup_script = '''#!/bin/bash
# 项目设置脚本

set -e

echo "设置Python后端项目..."

# 创建虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 升级pip
pip install --upgrade pip

# 安装依赖
echo "安装依赖..."
pip install -r requirements.txt
pip install -r requirements-dev.txt

# 复制环境配置
if [ ! -f ".env" ]; then
    echo "创建环境配置文件..."
    cp .env.example .env
    echo "请编辑 .env 文件以配置您的环境"
fi

# 创建日志目录
mkdir -p logs

echo "设置完成！"
echo "运行 'source venv/bin/activate' 激活虚拟环境"
echo "运行 'python src/main.py' 启动应用"
'''
        
        setup_file = self.project_dir / "scripts" / "setup.sh"
        with open(setup_file, 'w', encoding='utf-8') as f:
            f.write(setup_script)
        
        # 添加执行权限
        os.chmod(setup_file, 0o755)
        
        self.created_files.append(setup_file)
        print(f"  创建文件: {setup_file}")
        
        # deploy.sh
        deploy_script = '''#!/bin/bash
# 部署脚本

set -e

echo "部署应用..."

# 构建Docker镜像
echo "构建Docker镜像..."
docker build -t backend-demo .

# 启动服务
echo "启动服务..."
docker-compose up -d

# 等待服务启动
echo "等待服务启动..."
sleep 10

# 健康检查
echo "执行健康检查..."
curl -f http://localhost:8000/health || {
    echo "健康检查失败"
    docker-compose logs web
    exit 1
}

echo "部署成功！"
echo "应用访问地址: http://localhost:8000"
echo "健康检查: http://localhost:8000/health"
'''
        
        deploy_file = self.project_dir / "scripts" / "deploy.sh"
        with open(deploy_file, 'w', encoding='utf-8') as f:
            f.write(deploy_script)
        
        # 添加执行权限
        os.chmod(deploy_file, 0o755)
        
        self.created_files.append(deploy_file)
        print(f"  创建文件: {deploy_file}")
        
        return True
    
    def create_documentation(self):
        """创建项目文档"""
        print("\n=== 创建项目文档 ===")
        
        readme_content = '''# Backend Deployment Demo

这是一个演示Python后端应用部署配置的项目。

## 功能特性

- FastAPI Web框架
- Docker容器化
- 环境变量配置管理
- 健康检查端点
- 日志记录
- 数据库集成（PostgreSQL）
- Redis缓存

## 快速开始

### 本地开发

1. 克隆项目并进入目录
2. 运行设置脚本：
   ```bash
   ./scripts/setup.sh
   ```
3. 激活虚拟环境：
   ```bash
   source venv/bin/activate
   ```
4. 启动应用：
   ```bash
   python src/main.py
   ```

### Docker部署

1. 使用Docker Compose启动：
   ```bash
   docker-compose up -d
   ```
2. 访问应用：http://localhost:8000

## API端点

- `GET /` - 根端点
- `GET /health` - 健康检查
- `GET /info` - 应用信息

## 环境配置

复制 `.env.example` 到 `.env` 并根据需要修改配置。

## 项目结构

```
backend-deployment-demo/
├── src/                 # 应用源码
├── config/             # 配置文件
├── scripts/            # 部署脚本
├── tests/              # 测试文件
├── logs/               # 日志文件
├── docker/             # Docker相关文件
├── requirements.txt    # Python依赖
├── Dockerfile         # Docker镜像定义
└── docker-compose.yml # Docker Compose配置
```

## 部署说明

详细的部署说明请参考项目文档。
'''
        
        readme_file = self.project_dir / "README.md"
        with open(readme_file, 'w', encoding='utf-8') as f:
            f.write(readme_content)
        
        self.created_files.append(readme_file)
        print(f"  创建文件: {readme_file}")
        
        return True
    
    def create_tests(self):
        """创建测试文件"""
        print("\n=== 创建测试文件 ===")
        
        test_code = '''"""
应用测试
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_root():
    """测试根端点"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    """测试健康检查端点"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert "version" in data

def test_app_info():
    """测试应用信息端点"""
    response = client.get("/info")
    assert response.status_code == 200
    data = response.json()
    assert "app_name" in data
    assert "environment" in data
'''
        
        test_file = self.project_dir / "tests" / "test_main.py"
        with open(test_file, 'w', encoding='utf-8') as f:
            f.write(test_code)
        
        self.created_files.append(test_file)
        print(f"  创建文件: {test_file}")
        
        # __init__.py for tests
        init_file = self.project_dir / "tests" / "__init__.py"
        with open(init_file, 'w', encoding='utf-8') as f:
            f.write("")
        
        self.created_files.append(init_file)
        print(f"  创建文件: {init_file}")
        
        return True
    
    def run_project_setup(self):
        """运行完整的项目设置"""
        print(f"创建部署配置项目: {self.project_name}")
        print("=" * 50)
        
        try:
            # 执行所有设置步骤
            self.create_project_structure()
            self.create_application_code()
            self.create_requirements_files()
            self.create_environment_files()
            self.create_docker_files()
            self.create_scripts()
            self.create_documentation()
            self.create_tests()
            
            print(f"\n✅ 项目创建成功！")
            print(f"项目位置: {self.project_dir.absolute()}")
            
            print(f"\n创建的文件:")
            for file_path in self.created_files:
                print(f"  ✓ {file_path}")
            
            print(f"\n下一步:")
            print(f"1. cd {self.project_name}")
            print(f"2. ./scripts/setup.sh")
            print(f"3. source venv/bin/activate")
            print(f"4. python src/main.py")
            
            return True
            
        except Exception as e:
            print(f"❌ 项目创建失败: {e}")
            return False


def main():
    """主函数"""
    print("Python后端部署配置实践项目")
    print("=" * 50)
    
    # 创建项目
    project = DeploymentSetupProject()
    success = project.run_project_setup()
    
    if success:
        print("\n🎉 恭喜！您已成功创建了一个完整的部署配置项目。")
        print("\n这个项目包含了:")
        print("  • FastAPI应用代码")
        print("  • Docker容器化配置")
        print("  • 环境变量管理")
        print("  • 部署脚本")
        print("  • 测试代码")
        print("  • 完整的项目文档")
        
        print("\n您可以使用这个项目来:")
        print("  • 学习Python应用的部署配置")
        print("  • 实践Docker容器化")
        print("  • 了解环境变量管理")
        print("  • 体验完整的开发到部署流程")
    else:
        print("\n❌ 项目创建失败，请检查错误信息并重试。")


if __name__ == "__main__":
    main()