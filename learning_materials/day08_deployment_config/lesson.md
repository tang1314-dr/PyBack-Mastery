# 第8天：项目配置和部署

## 学习目标

通过本模块的学习，你将掌握：

1. **虚拟环境管理** - 使用venv、virtualenv和conda管理Python环境
2. **依赖管理** - 使用requirements.txt和Poetry管理项目依赖
3. **环境变量配置** - 使用.env文件和环境变量管理配置
4. **Docker容器化** - 使用Docker打包和部署Python应用
5. **日志记录和监控** - 实现应用日志记录和错误监控

## 为什么需要项目配置和部署？

在开发Python后端应用时，正确的项目配置和部署策略至关重要：

- **环境隔离**：避免不同项目之间的依赖冲突
- **依赖管理**：确保项目在不同环境中的一致性
- **配置管理**：安全地管理敏感信息和环境特定配置
- **容器化部署**：实现应用的可移植性和可扩展性
- **监控和调试**：及时发现和解决生产环境问题

## 1. 虚拟环境管理

### 1.1 使用venv（Python内置）

```bash
# 创建虚拟环境
python -m venv myproject_env

# 激活虚拟环境（Linux/Mac）
source myproject_env/bin/activate

# 激活虚拟环境（Windows）
myproject_env\Scripts\activate

# 停用虚拟环境
deactivate
```

### 1.2 使用virtualenv

```bash
# 安装virtualenv
pip install virtualenv

# 创建虚拟环境
virtualenv myproject_env

# 指定Python版本
virtualenv -p python3.9 myproject_env
```

### 1.3 使用conda

```bash
# 创建conda环境
conda create -n myproject python=3.9

# 激活环境
conda activate myproject

# 停用环境
conda deactivate

# 列出所有环境
conda env list
```

## 2. 依赖管理

### 2.1 使用requirements.txt

requirements.txt是Python项目中最常用的依赖管理文件：

```txt
# requirements.txt 示例
fastapi>=0.100.0
uvicorn[standard]>=0.20.0
sqlalchemy>=2.0.0
pydantic>=2.0.0
python-dotenv>=1.0.0

# 开发依赖
pytest>=7.0.0
black>=22.0.0
flake8>=5.0.0
```

常用命令：
```bash
# 安装依赖
pip install -r requirements.txt

# 生成requirements.txt
pip freeze > requirements.txt

# 安装开发依赖
pip install -r requirements-dev.txt
```

### 2.2 使用Poetry（现代依赖管理）

Poetry提供了更现代的依赖管理方式：

```bash
# 安装Poetry
curl -sSL https://install.python-poetry.org | python3 -

# 初始化新项目
poetry new myproject

# 在现有项目中初始化
poetry init

# 添加依赖
poetry add fastapi
poetry add pytest --group dev

# 安装依赖
poetry install

# 激活虚拟环境
poetry shell

# 运行命令
poetry run python main.py
```

pyproject.toml示例：
```toml
[tool.poetry]
name = "myproject"
version = "0.1.0"
description = "My Python backend project"

[tool.poetry.dependencies]
python = "^3.8"
fastapi = "^0.100.0"
uvicorn = {extras = ["standard"], version = "^0.20.0"}

[tool.poetry.group.dev.dependencies]
pytest = "^7.0.0"
black = "^22.0.0"
flake8 = "^5.0.0"
```
## 3. 环境变量配置管理

### 3.1 使用.env文件

创建.env文件来管理环境特定的配置：

```env
# .env 文件示例
DATABASE_URL=postgresql://user:password@localhost/mydb
SECRET_KEY=your-secret-key-here
DEBUG=True
API_KEY=your-api-key
REDIS_URL=redis://localhost:6379
```

### 3.2 使用python-dotenv加载环境变量

```python
# config.py
import os
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

class Settings:
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "fallback-secret-key")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    API_KEY: str = os.getenv("API_KEY", "")
    
    # 验证必需的环境变量
    def __post_init__(self):
        if not self.SECRET_KEY:
            raise ValueError("SECRET_KEY environment variable is required")

settings = Settings()
```

### 3.3 使用Pydantic Settings

```python
# config.py
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "sqlite:///./test.db"
    secret_key: str
    debug: bool = False
    api_key: Optional[str] = None
    redis_url: str = "redis://localhost:6379"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

### 3.4 环境变量最佳实践

1. **敏感信息不要提交到版本控制**
2. **使用不同的.env文件管理不同环境**
3. **提供合理的默认值**
4. **验证必需的环境变量**

```bash
# 不同环境的配置文件
.env.development
.env.staging  
.env.production
.env.local    # 本地开发覆盖
```
## 4. Docker容器化

### 4.1 Dockerfile基础

创建Dockerfile来容器化Python应用：

```dockerfile
# Dockerfile
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 复制依赖文件
COPY requirements.txt .

# 安装依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码
COPY . .

# 暴露端口
EXPOSE 8000

# 启动命令
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 4.2 多阶段构建优化

```dockerfile
# 多阶段构建Dockerfile
FROM python:3.9-slim as builder

WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

FROM python:3.9-slim

# 创建非root用户
RUN useradd --create-home --shell /bin/bash app

WORKDIR /app

# 复制依赖
COPY --from=builder /root/.local /home/app/.local
COPY --chown=app:app . .

USER app

# 更新PATH
ENV PATH=/home/app/.local/bin:$PATH

EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 4.3 Docker Compose

使用docker-compose.yml管理多服务应用：

```yaml
# docker-compose.yml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://postgres:password@db:5432/myapp
      - REDIS_URL=redis://redis:6379
    depends_on:
      - db
      - redis
    volumes:
      - .:/app
    command: uvicorn main:app --host 0.0.0.0 --port 8000 --reload

  db:
    image: postgres:13
    environment:
      POSTGRES_DB: myapp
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
```

### 4.4 Docker常用命令

```bash
# 构建镜像
docker build -t myapp .

# 运行容器
docker run -p 8000:8000 myapp

# 使用docker-compose
docker-compose up -d
docker-compose down
docker-compose logs web

# 进入容器
docker exec -it container_name bash
```
## 5. 日志记录和错误监控

### 5.1 Python标准库logging

```python
# logging_config.py
import logging
import sys
from pathlib import Path

def setup_logging(log_level: str = "INFO", log_file: str = None):
    """配置应用日志"""
    
    # 创建日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # 配置根日志器
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # 文件处理器（如果指定了日志文件）
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)
    
    return root_logger

# 使用示例
logger = setup_logging("INFO", "logs/app.log")
```

### 5.2 结构化日志记录

```python
# structured_logging.py
import logging
import json
from datetime import datetime
from typing import Dict, Any

class JSONFormatter(logging.Formatter):
    """JSON格式的日志格式化器"""
    
    def format(self, record: logging.LogRecord) -> str:
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "function": record.funcName,
            "line": record.lineno
        }
        
        # 添加额外的字段
        if hasattr(record, 'user_id'):
            log_entry['user_id'] = record.user_id
        if hasattr(record, 'request_id'):
            log_entry['request_id'] = record.request_id
            
        return json.dumps(log_entry)

# 配置JSON日志
def setup_json_logging():
    logger = logging.getLogger()
    handler = logging.StreamHandler()
    handler.setFormatter(JSONFormatter())
    logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    
    return logger
```

### 5.3 FastAPI日志集成

```python
# main.py
import logging
import time
import uuid
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# 设置日志
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    """记录HTTP请求日志"""
    request_id = str(uuid.uuid4())
    start_time = time.time()
    
    # 记录请求开始
    logger.info(
        "Request started",
        extra={
            "request_id": request_id,
            "method": request.method,
            "url": str(request.url),
            "client_ip": request.client.host
        }
    )
    
    response = await call_next(request)
    
    # 记录请求完成
    process_time = time.time() - start_time
    logger.info(
        "Request completed",
        extra={
            "request_id": request_id,
            "status_code": response.status_code,
            "process_time": process_time
        }
    )
    
    return response
```
### 5.4 错误监控和告警

```python
# error_monitoring.py
import logging
import traceback
from typing import Optional
from fastapi import HTTPException
from fastapi.responses import JSONResponse

class ErrorMonitor:
    """错误监控类"""
    
    def __init__(self, logger: logging.Logger):
        self.logger = logger
    
    def log_error(self, error: Exception, context: Optional[dict] = None):
        """记录错误信息"""
        error_info = {
            "error_type": type(error).__name__,
            "error_message": str(error),
            "traceback": traceback.format_exc(),
            "context": context or {}
        }
        
        self.logger.error("Application error occurred", extra=error_info)
        
        # 这里可以集成外部监控服务
        # 如 Sentry, Rollbar, 或发送邮件/Slack通知
    
    def handle_http_exception(self, request, exc: HTTPException):
        """处理HTTP异常"""
        self.log_error(exc, {
            "url": str(request.url),
            "method": request.method,
            "status_code": exc.status_code
        })
        
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

# 全局异常处理器
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

app = FastAPI()
error_monitor = ErrorMonitor(logging.getLogger(__name__))

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """全局异常处理"""
    error_monitor.log_error(exc, {
        "url": str(request.url),
        "method": request.method
    })
    
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
```

### 5.5 健康检查和监控端点

```python
# health_check.py
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import psutil
import os

app = FastAPI()

@app.get("/health")
async def health_check():
    """基础健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": os.getenv("APP_VERSION", "unknown")
    }

@app.get("/health/detailed")
async def detailed_health_check(db: Session = Depends(get_db)):
    """详细健康检查"""
    health_status = {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "checks": {}
    }
    
    # 数据库连接检查
    try:
        db.execute("SELECT 1")
        health_status["checks"]["database"] = "healthy"
    except Exception as e:
        health_status["checks"]["database"] = f"unhealthy: {str(e)}"
        health_status["status"] = "unhealthy"
    
    # 系统资源检查
    try:
        cpu_percent = psutil.cpu_percent()
        memory_percent = psutil.virtual_memory().percent
        disk_percent = psutil.disk_usage('/').percent
        
        health_status["checks"]["system"] = {
            "cpu_usage": f"{cpu_percent}%",
            "memory_usage": f"{memory_percent}%",
            "disk_usage": f"{disk_percent}%"
        }
    except Exception as e:
        health_status["checks"]["system"] = f"error: {str(e)}"
    
    return health_status
```

## 6. 部署最佳实践

### 6.1 生产环境配置清单

- [ ] 使用环境变量管理配置
- [ ] 设置适当的日志级别
- [ ] 配置错误监控和告警
- [ ] 实现健康检查端点
- [ ] 使用HTTPS和安全头
- [ ] 配置数据库连接池
- [ ] 设置适当的超时时间
- [ ] 实现优雅关闭
- [ ] 配置负载均衡
- [ ] 设置监控和指标收集

### 6.2 安全考虑

```python
# security_config.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app = FastAPI()

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # 生产环境中指定具体域名
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# 信任的主机
app.add_middleware(
    TrustedHostMiddleware, 
    allowed_hosts=["yourdomain.com", "*.yourdomain.com"]
)

# 安全头
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    return response
```

## 总结

通过本模块的学习，你已经掌握了：

1. **虚拟环境管理**：使用venv、virtualenv和conda隔离项目环境
2. **依赖管理**：使用requirements.txt和Poetry管理项目依赖
3. **配置管理**：使用环境变量和.env文件管理应用配置
4. **容器化部署**：使用Docker和Docker Compose部署应用
5. **日志监控**：实现结构化日志记录和错误监控

这些技能将帮助你构建可维护、可扩展的生产级Python后端应用。

## 下一步

- 学习CI/CD流水线配置
- 了解云平台部署（AWS、Azure、GCP）
- 学习Kubernetes容器编排
- 掌握性能监控和优化技术