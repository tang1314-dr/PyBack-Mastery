#!/usr/bin/env python3
"""
Docker容器化示例

这个脚本演示了Docker容器化的相关概念和实践，包括：
1. 生成Dockerfile
2. 创建docker-compose.yml
3. 容器健康检查
4. 多阶段构建示例

运行方式：
python example4_docker_containerization.py
"""

import os
import sys
from pathlib import Path
from typing import Dict, List
import json


class DockerfileGenerator:
    """Dockerfile生成器"""
    
    def __init__(self):
        self.base_image = "python:3.9-slim"
        self.working_dir = "/app"
        self.port = 8000
        self.requirements_file = "requirements.txt"
    
    def generate_basic_dockerfile(self) -> str:
        """生成基础Dockerfile"""
        dockerfile_content = f"""# 基础Python镜像
FROM {self.base_image}

# 设置工作目录
WORKDIR {self.working_dir}

# 设置环境变量
ENV PYTHONDONTWRITEBYTECODE=1 \\
    PYTHONUNBUFFERED=1 \\
    PIP_NO_CACHE_DIR=1 \\
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 安装系统依赖
RUN apt-get update \\
    && apt-get install -y --no-install-recommends \\
        build-essential \\
        curl \\
    && rm -rf /var/lib/apt/lists/*

# 复制并安装Python依赖
COPY {self.requirements_file} .
RUN pip install --no-cache-dir -r {self.requirements_file}

# 复制应用代码
COPY . .

# 创建非root用户
RUN useradd --create-home --shell /bin/bash app \\
    && chown -R app:app {self.working_dir}
USER app

# 暴露端口
EXPOSE {self.port}

# 健康检查
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD curl -f http://localhost:{self.port}/health || exit 1

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "{self.port}"]
"""
        return dockerfile_content
    
    def generate_multistage_dockerfile(self) -> str:
        """生成多阶段构建Dockerfile"""
        dockerfile_content = f"""# 多阶段构建Dockerfile

# 构建阶段
FROM {self.base_image} as builder

WORKDIR {self.working_dir}

# 安装构建依赖
RUN apt-get update \\
    && apt-get install -y --no-install-recommends \\
        build-essential \\
        gcc \\
    && rm -rf /var/lib/apt/lists/*

# 复制并安装Python依赖
COPY {self.requirements_file} .
RUN pip install --user --no-cache-dir -r {self.requirements_file}

# 运行阶段
FROM {self.base_image}

WORKDIR {self.working_dir}

# 创建非root用户
RUN useradd --create-home --shell /bin/bash app

# 从构建阶段复制已安装的包
COPY --from=builder /root/.local /home/app/.local

# 复制应用代码
COPY --chown=app:app . .

# 切换到非root用户
USER app

# 更新PATH以包含用户安装的包
ENV PATH=/home/app/.local/bin:$PATH

# 暴露端口
EXPOSE {self.port}

# 健康检查
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \\
    CMD python -c "import requests; requests.get('http://localhost:{self.port}/health')" || exit 1

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "{self.port}"]
"""
        return dockerfile_content
    
    def generate_dockerignore(self) -> str:
        """生成.dockerignore文件"""
        dockerignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/
.venv/
.env/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Git
.git/
.gitignore

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# Documentation
docs/_build/

# Logs
*.log
logs/

# Database
*.db
*.sqlite3

# Environment files
.env
.env.local
.env.*.local

# Docker
Dockerfile*
docker-compose*.yml
.dockerignore

# CI/CD
.github/
.gitlab-ci.yml
"""
        return dockerignore_content


class DockerComposeGenerator:
    """Docker Compose生成器"""
    
    def __init__(self):
        self.version = "3.8"
        self.app_name = "backend-app"
    
    def generate_basic_compose(self) -> str:
        """生成基础docker-compose.yml"""
        compose_content = f"""version: '{self.version}'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=false
      - DATABASE_URL=postgresql://postgres:password@db:5432/myapp
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - .:/app
    restart: unless-stopped

  db:
    image: postgres:13-alpine
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"
    restart: unless-stopped

  redis:
    image: redis:6-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:
"""
        return compose_content
    
    def generate_production_compose(self) -> str:
        """生成生产环境docker-compose.yml"""
        compose_content = f"""version: '{self.version}'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DEBUG=false
      - DATABASE_URL=postgresql://postgres:${{POSTGRES_PASSWORD}}@db:5432/myapp
      - REDIS_URL=redis://redis:6379
      - SECRET_KEY=${{SECRET_KEY}}
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s

  db:
    image: postgres:13-alpine
    environment:
      POSTGRES_DB: myapp
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: ${{POSTGRES_PASSWORD}}
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  redis:
    image: redis:6-alpine
    volumes:
      - redis_data:/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 3s
      retries: 3

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - web
    restart: unless-stopped

volumes:
  postgres_data:
  redis_data:

networks:
  default:
    driver: bridge
"""
        return compose_content
    
    def generate_development_compose(self) -> str:
        """生成开发环境docker-compose.override.yml"""
        compose_content = f"""version: '{self.version}'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile.dev
    environment:
      - DEBUG=true
      - LOG_LEVEL=DEBUG
    volumes:
      - .:/app
      - /app/__pycache__
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload
    ports:
      - "8000:8000"

  db:
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: myapp_dev

  redis:
    ports:
      - "6379:6379"

  # 开发工具
  adminer:
    image: adminer
    ports:
      - "8080:8080"
    depends_on:
      - db

  redis-commander:
    image: rediscommander/redis-commander:latest
    environment:
      - REDIS_HOSTS=local:redis:6379
    ports:
      - "8081:8081"
    depends_on:
      - redis
"""
        return compose_content


class ContainerHealthChecker:
    """容器健康检查器"""
    
    def __init__(self):
        self.health_endpoints = []
    
    def generate_health_check_script(self) -> str:
        """生成健康检查脚本"""
        script_content = """#!/bin/bash
# 容器健康检查脚本

set -e

# 检查应用端口是否可访问
if ! curl -f http://localhost:8000/health >/dev/null 2>&1; then
    echo "Health check failed: Application not responding"
    exit 1
fi

# 检查数据库连接
if ! python -c "
import os
import sys
try:
    from sqlalchemy import create_engine
    engine = create_engine(os.getenv('DATABASE_URL', 'sqlite:///./test.db'))
    with engine.connect() as conn:
        conn.execute('SELECT 1')
    print('Database connection: OK')
except Exception as e:
    print(f'Database connection failed: {e}')
    sys.exit(1)
" 2>/dev/null; then
    echo "Health check failed: Database connection error"
    exit 1
fi

# 检查Redis连接（如果配置了）
if [ -n "$REDIS_URL" ]; then
    if ! python -c "
import os
import sys
try:
    import redis
    r = redis.from_url(os.getenv('REDIS_URL'))
    r.ping()
    print('Redis connection: OK')
except Exception as e:
    print(f'Redis connection failed: {e}')
    sys.exit(1)
" 2>/dev/null; then
        echo "Health check failed: Redis connection error"
        exit 1
    fi
fi

echo "All health checks passed"
exit 0
"""
        return script_content
    
    def generate_python_health_check(self) -> str:
        """生成Python健康检查代码"""
        health_check_code = """# health_check.py
import os
import sys
import asyncio
import aiohttp
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

async def check_application_health():
    \"\"\"检查应用健康状态\"\"\"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('http://localhost:8000/health') as response:
                if response.status == 200:
                    return True
    except Exception:
        pass
    return False

def check_database_health():
    \"\"\"检查数据库健康状态\"\"\"
    try:
        database_url = os.getenv('DATABASE_URL', 'sqlite:///./test.db')
        engine = create_engine(database_url)
        with engine.connect() as conn:
            conn.execute('SELECT 1')
        return True
    except SQLAlchemyError:
        return False

async def main():
    \"\"\"主健康检查函数\"\"\"
    checks = {
        'application': await check_application_health(),
        'database': check_database_health()
    }
    
    all_healthy = all(checks.values())
    
    print(f"Health check results: {checks}")
    
    if all_healthy:
        print("All systems healthy")
        sys.exit(0)
    else:
        print("Some systems unhealthy")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
"""
        return health_check_code


def demonstrate_docker_commands():
    """演示Docker常用命令"""
    print("=== Docker常用命令 ===")
    
    commands = {
        "构建镜像": [
            "docker build -t myapp .",
            "docker build -t myapp:v1.0 .",
            "docker build --no-cache -t myapp ."
        ],
        "运行容器": [
            "docker run -p 8000:8000 myapp",
            "docker run -d --name myapp-container myapp",
            "docker run -e DEBUG=true -p 8000:8000 myapp"
        ],
        "容器管理": [
            "docker ps                    # 查看运行中的容器",
            "docker ps -a                 # 查看所有容器",
            "docker stop container_name   # 停止容器",
            "docker rm container_name     # 删除容器",
            "docker logs container_name   # 查看日志"
        ],
        "镜像管理": [
            "docker images               # 查看镜像",
            "docker rmi image_name       # 删除镜像",
            "docker system prune         # 清理未使用的资源"
        ],
        "Docker Compose": [
            "docker-compose up -d        # 后台启动服务",
            "docker-compose down         # 停止并删除服务",
            "docker-compose logs web     # 查看服务日志",
            "docker-compose exec web bash # 进入容器"
        ]
    }
    
    for category, cmd_list in commands.items():
        print(f"\n{category}:")
        for cmd in cmd_list:
            print(f"  {cmd}")


def create_nginx_config():
    """创建Nginx配置文件"""
    nginx_config = """events {
    worker_connections 1024;
}

http {
    upstream backend {
        server web:8000;
    }

    server {
        listen 80;
        server_name localhost;

        location / {
            proxy_pass http://backend;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }

        location /health {
            access_log off;
            proxy_pass http://backend;
        }
    }

    # HTTPS配置（需要SSL证书）
    # server {
    #     listen 443 ssl;
    #     server_name localhost;
    #     
    #     ssl_certificate /etc/nginx/ssl/cert.pem;
    #     ssl_certificate_key /etc/nginx/ssl/key.pem;
    #     
    #     location / {
    #         proxy_pass http://backend;
    #         proxy_set_header Host $host;
    #         proxy_set_header X-Real-IP $remote_addr;
    #         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    #         proxy_set_header X-Forwarded-Proto $scheme;
    #     }
    # }
}
"""
    return nginx_config


def main():
    """主函数"""
    print("Docker容器化示例")
    print("=" * 50)
    
    # 创建生成器
    dockerfile_gen = DockerfileGenerator()
    compose_gen = DockerComposeGenerator()
    health_checker = ContainerHealthChecker()
    
    # 生成Dockerfile
    print("=== 生成Dockerfile ===")
    
    basic_dockerfile = dockerfile_gen.generate_basic_dockerfile()
    with open("Dockerfile", 'w', encoding='utf-8') as f:
        f.write(basic_dockerfile)
    print("✅ 已生成基础Dockerfile")
    
    multistage_dockerfile = dockerfile_gen.generate_multistage_dockerfile()
    with open("Dockerfile.multistage", 'w', encoding='utf-8') as f:
        f.write(multistage_dockerfile)
    print("✅ 已生成多阶段构建Dockerfile")
    
    dockerignore = dockerfile_gen.generate_dockerignore()
    with open(".dockerignore", 'w', encoding='utf-8') as f:
        f.write(dockerignore)
    print("✅ 已生成.dockerignore文件")
    
    # 生成Docker Compose文件
    print("\n=== 生成Docker Compose文件 ===")
    
    basic_compose = compose_gen.generate_basic_compose()
    with open("docker-compose.yml", 'w', encoding='utf-8') as f:
        f.write(basic_compose)
    print("✅ 已生成基础docker-compose.yml")
    
    prod_compose = compose_gen.generate_production_compose()
    with open("docker-compose.prod.yml", 'w', encoding='utf-8') as f:
        f.write(prod_compose)
    print("✅ 已生成生产环境docker-compose.prod.yml")
    
    dev_compose = compose_gen.generate_development_compose()
    with open("docker-compose.override.yml", 'w', encoding='utf-8') as f:
        f.write(dev_compose)
    print("✅ 已生成开发环境docker-compose.override.yml")
    
    # 生成健康检查脚本
    print("\n=== 生成健康检查脚本 ===")
    
    health_script = health_checker.generate_health_check_script()
    with open("health_check.sh", 'w', encoding='utf-8') as f:
        f.write(health_script)
    os.chmod("health_check.sh", 0o755)  # 添加执行权限
    print("✅ 已生成健康检查脚本")
    
    health_py = health_checker.generate_python_health_check()
    with open("health_check.py", 'w', encoding='utf-8') as f:
        f.write(health_py)
    print("✅ 已生成Python健康检查代码")
    
    # 生成Nginx配置
    print("\n=== 生成Nginx配置 ===")
    nginx_config = create_nginx_config()
    with open("nginx.conf", 'w', encoding='utf-8') as f:
        f.write(nginx_config)
    print("✅ 已生成Nginx配置文件")
    
    # 演示Docker命令
    demonstrate_docker_commands()
    
    print("\n=== Docker最佳实践 ===")
    best_practices = [
        "1. 使用多阶段构建减小镜像大小",
        "2. 使用非root用户运行应用",
        "3. 设置适当的健康检查",
        "4. 使用.dockerignore减少构建上下文",
        "5. 固定基础镜像版本",
        "6. 合并RUN指令减少层数",
        "7. 使用环境变量配置应用",
        "8. 实现优雅关闭",
        "9. 设置资源限制",
        "10. 使用Docker Compose管理多服务应用"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print("\n示例运行完成！")
    print("生成的文件:")
    files = [
        "Dockerfile", "Dockerfile.multistage", ".dockerignore",
        "docker-compose.yml", "docker-compose.prod.yml", "docker-compose.override.yml",
        "health_check.sh", "health_check.py", "nginx.conf"
    ]
    for file in files:
        if Path(file).exists():
            print(f"  ✅ {file}")


if __name__ == "__main__":
    main()