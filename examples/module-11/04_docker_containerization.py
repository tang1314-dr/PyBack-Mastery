#!/usr/bin/env python3
"""
Docker容器化示例

演示如何使用Docker容器化Python应用，包括Dockerfile编写和Docker Compose配置。
"""

import subprocess
import sys
from pathlib import Path
from typing import Dict, List


def create_dockerfile_example():
    """创建Dockerfile示例"""
    print("=== 创建Dockerfile示例 ===")
    
    dockerfile_content = """# 使用官方Python运行时作为基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1 \\
    PIP_NO_CACHE_DIR=1 \\
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 安装系统依赖
RUN apt-get update \\
    && apt-get install -y --no-install-recommends \\
        gcc \\
        && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 创建非root用户
RUN adduser --disabled-password --gecos '' appuser \\
    && chown -R appuser:appuser /app
USER appuser

# 暴露端口
EXPOSE 8000

# 健康检查
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:8000/health || exit 1

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    
    dockerfile_path = Path("example_Dockerfile")
    with open(dockerfile_path, 'w', encoding='utf-8') as f:
        f.write(dockerfile_content)
    
    print(f"✅ 创建文件: {dockerfile_path}")
    return dockerfile_path


def create_multistage_dockerfile():
    """创建多阶段构建Dockerfile示例"""
    print("\n=== 创建多阶段构建Dockerfile示例 ===")
    
    multistage_content = """# 多阶段构建Dockerfile
# 第一阶段：构建阶段
FROM python:3.9-slim as builder

WORKDIR /app

# 安装构建依赖
RUN apt-get update \\
    && apt-get install -y --no-install-recommends \\
        gcc \\
        && rm -rf /var/lib/apt/lists/*

# 复制并安装Python依赖
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# 第二阶段：运行阶段
FROM python:3.9-slim

# 创建应用用户
RUN adduser --disabled-password --gecos '' appuser

WORKDIR /app

# 从构建阶段复制已安装的包
COPY --from=builder /root/.local /home/appuser/.local

# 复制应用代码
COPY --chown=appuser:appuser . .

# 切换到应用用户
USER appuser

# 更新PATH以包含用户安装的包
ENV PATH=/home/appuser/.local/bin:$PATH

# 暴露端口
EXPOSE 8000

# 健康检查
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD python -c "import requests; requests.get('http://localhost:8000/health')" || exit 1

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
    
    multistage_path = Path("example_Dockerfile.multistage")
    with open(multistage_path, 'w', encoding='utf-8') as f:
        f.write(multistage_content)
    
    print(f"✅ 创建文件: {multistage_path}")
    return multistage_path


def create_docker_compose_example():
    """创建Docker Compose示例"""
    print("\n=== 创建Docker Compose示例 ===")
    
    compose_content = """version: '3.8'

services:
  # Web应用服务
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/myapp
      - REDIS_URL=redis://redis:6379
      - ENVIRONMENT=development
      - DEBUG=true
    depends_on:
      - db
      - redis
    volumes:
      - .:/app
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  # PostgreSQL数据库
  db:
    image: postgres:13-alpine
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "5432:5432"
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Redis缓存
  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 3

  # Nginx反向代理（可选）
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:

networks:
  default:
    name: myapp_network
"""
    
    compose_path = Path("example_docker-compose.yml")
    with open(compose_path, 'w', encoding='utf-8') as f:
        f.write(compose_content)
    
    print(f"✅ 创建文件: {compose_path}")
    return compose_path


def create_dockerignore_example():
    """创建.dockerignore示例"""
    print("\n=== 创建.dockerignore示例 ===")
    
    dockerignore_content = """# Git相关
.git
.gitignore

# Python相关
__pycache__
*.pyc
*.pyo
*.pyd
.Python
env
pip-log.txt
pip-delete-this-directory.txt
.tox
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.log
.git
.mypy_cache
.pytest_cache
.hypothesis

# 虚拟环境
venv/
env/
ENV/

# IDE相关
.vscode/
.idea/
*.swp
*.swo
*~

# 操作系统相关
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# 项目特定
*.sqlite
*.db
logs/
tmp/
temp/

# 文档和README
README.md
docs/

# 测试相关
tests/
test_*.py
*_test.py

# 开发工具配置
.env.local
.env.development
docker-compose.override.yml
"""
    
    dockerignore_path = Path("example_.dockerignore")
    with open(dockerignore_path, 'w', encoding='utf-8') as f:
        f.write(dockerignore_content)
    
    print(f"✅ 创建文件: {dockerignore_path}")
    return dockerignore_path


def create_nginx_config():
    """创建Nginx配置示例"""
    print("\n=== 创建Nginx配置示例 ===")
    
    nginx_content = """events {
    worker_connections 1024;
}

http {
    upstream app {
        server web:8000;
    }

    server {
        listen 80;
        server_name localhost;

        # 日志配置
        access_log /var/log/nginx/access.log;
        error_log /var/log/nginx/error.log;

        # 安全头
        add_header X-Frame-Options "SAMEORIGIN" always;
        add_header X-XSS-Protection "1; mode=block" always;
        add_header X-Content-Type-Options "nosniff" always;

        # 代理配置
        location / {
            proxy_pass http://app;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
            
            # 超时设置
            proxy_connect_timeout 60s;
            proxy_send_timeout 60s;
            proxy_read_timeout 60s;
        }

        # 健康检查
        location /health {
            proxy_pass http://app/health;
            access_log off;
        }

        # 静态文件（如果有）
        location /static/ {
            alias /app/static/;
            expires 1y;
            add_header Cache-Control "public, immutable";
        }
    }
}
"""
    
    nginx_path = Path("example_nginx.conf")
    with open(nginx_path, 'w', encoding='utf-8') as f:
        f.write(nginx_content)
    
    print(f"✅ 创建文件: {nginx_path}")
    return nginx_path


def demonstrate_docker_commands():
    """演示Docker常用命令"""
    print("\n=== Docker常用命令 ===")
    
    commands = {
        "镜像管理": [
            "docker build -t myapp .",
            "docker images",
            "docker rmi myapp",
            "docker pull python:3.9-slim"
        ],
        "容器管理": [
            "docker run -d -p 8000:8000 myapp",
            "docker ps",
            "docker stop container_id",
            "docker rm container_id"
        ],
        "Docker Compose": [
            "docker-compose up -d",
            "docker-compose down",
            "docker-compose logs web",
            "docker-compose exec web bash"
        ],
        "调试和维护": [
            "docker exec -it container_id bash",
            "docker logs container_id",
            "docker inspect container_id",
            "docker system prune"
        ]
    }
    
    for category, cmd_list in commands.items():
        print(f"\n{category}:")
        for cmd in cmd_list:
            print(f"  {cmd}")


def check_docker_installation():
    """检查Docker安装状态"""
    print("\n=== 检查Docker安装状态 ===")
    
    try:
        # 检查Docker
        result = subprocess.run(
            ['docker', '--version'],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"✅ Docker已安装: {result.stdout.strip()}")
        
        # 检查Docker Compose
        result = subprocess.run(
            ['docker-compose', '--version'],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"✅ Docker Compose已安装: {result.stdout.strip()}")
        
        return True
        
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Docker未安装或不在PATH中")
        print("请访问 https://docs.docker.com/get-docker/ 安装Docker")
        return False


def main():
    """主函数"""
    print("Docker容器化示例")
    print("=" * 40)
    
    # 检查Docker安装
    docker_available = check_docker_installation()
    
    # 创建示例文件
    create_dockerfile_example()
    create_multistage_dockerfile()
    create_docker_compose_example()
    create_dockerignore_example()
    create_nginx_config()
    
    # 演示命令
    demonstrate_docker_commands()
    
    print("\nDocker容器化最佳实践:")
    print("1. 使用多阶段构建减小镜像大小")
    print("2. 创建非root用户运行应用")
    print("3. 使用.dockerignore排除不必要文件")
    print("4. 设置适当的健康检查")
    print("5. 使用环境变量配置应用")
    print("6. 实现优雅关闭处理")
    print("7. 使用Docker Compose管理多服务")
    
    if docker_available:
        print("\n可以尝试运行以下命令测试:")
        print("  docker build -t myapp -f example_Dockerfile .")
        print("  docker-compose -f example_docker-compose.yml up -d")


if __name__ == "__main__":
    main()