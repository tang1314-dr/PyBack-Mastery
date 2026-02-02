# 部署配置系统

一个完整的Python后端应用部署配置系统，演示了现代Python应用的部署最佳实践。

## 功能特性

- ✅ **FastAPI Web框架** - 现代、高性能的API框架
- ✅ **环境配置管理** - 使用环境变量和.env文件
- ✅ **结构化日志记录** - JSON格式日志，支持日志轮转
- ✅ **Docker容器化** - 多阶段构建，优化镜像大小
- ✅ **Docker Compose** - 多服务编排（Web、数据库、缓存）
- ✅ **健康检查** - 应用和服务健康监控
- ✅ **Nginx反向代理** - 负载均衡和安全头配置
- ✅ **生产环境配置** - 区分开发和生产环境

## 项目结构

```
deployment_config_system/
├── main.py                 # FastAPI应用主文件
├── config.py              # 配置管理
├── logging_config.py      # 日志配置
├── requirements.txt       # 生产依赖
├── requirements-dev.txt   # 开发依赖
├── Dockerfile            # Docker镜像定义
├── docker-compose.yml    # 开发环境编排
├── docker-compose.prod.yml # 生产环境编排
├── nginx.conf            # Nginx配置
├── .env.example          # 环境变量模板
├── .dockerignore         # Docker忽略文件
└── scripts/
    ├── setup.sh          # 环境设置脚本
    └── deploy.sh         # 部署脚本
```

## 快速开始

### 1. 本地开发

```bash
# 克隆项目
git clone <repository-url>
cd deployment_config_system

# 运行设置脚本
chmod +x scripts/setup.sh
./scripts/setup.sh

# 启动应用
python main.py
```

### 2. Docker开发环境

```bash
# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f web

# 停止服务
docker-compose down
```

### 3. 生产部署

```bash
# 运行部署脚本
chmod +x scripts/deploy.sh
./scripts/deploy.sh production
```

## API端点

- `GET /` - 根端点，返回应用信息
- `GET /health` - 健康检查端点
- `GET /info` - 应用详细信息
- `GET /config` - 应用配置（隐藏敏感信息）
- `GET /docs` - Swagger API文档
- `GET /redoc` - ReDoc API文档

## 环境配置

复制 `.env.example` 到 `.env` 并修改配置：

```bash
cp .env.example .env
```

主要配置项：

- `APP_NAME` - 应用名称
- `ENVIRONMENT` - 环境（development/staging/production）
- `DEBUG` - 调试模式
- `DATABASE_URL` - 数据库连接URL
- `REDIS_URL` - Redis连接URL
- `SECRET_KEY` - 应用密钥
- `LOG_LEVEL` - 日志级别

## 服务架构

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│    Nginx    │───▶│   FastAPI   │───▶│ PostgreSQL  │
│   (Port 80) │    │  (Port 8000)│    │ (Port 5432) │
└─────────────┘    └─────────────┘    └─────────────┘
                           │
                           ▼
                   ┌─────────────┐
                   │    Redis    │
                   │ (Port 6379) │
                   └─────────────┘
```

## 日志记录

应用使用结构化JSON日志记录：

```json
{
  "timestamp": "2024-01-01T12:00:00Z",
  "level": "INFO",
  "logger": "main",
  "message": "Request completed",
  "method": "GET",
  "url": "/health",
  "status_code": 200,
  "duration_ms": 45.2
}
```

日志文件位置：
- 应用日志：`logs/app.log`
- 错误日志：`logs/app_error.log`

## 健康检查

应用提供多层健康检查：

1. **基础健康检查** (`/health`) - 检查应用状态
2. **Docker健康检查** - 容器级别健康监控
3. **服务健康检查** - 数据库、Redis连接状态

## 监控和告警

生产环境包含监控组件：

- **Prometheus** - 指标收集 (http://localhost:9090)
- **Grafana** - 可视化仪表板 (http://localhost:3000)

## 安全配置

- 使用非root用户运行容器
- 设置安全HTTP头
- 环境变量管理敏感信息
- 网络隔离和访问控制

## 开发工具

```bash
# 代码格式化
black .

# 代码检查
flake8 .

# 类型检查
mypy .

# 运行测试
pytest

# 测试覆盖率
pytest --cov=.
```

## 部署选项

### 1. Docker Compose（推荐用于开发和小规模部署）

```bash
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### 2. Kubernetes（推荐用于生产环境）

```bash
# 创建命名空间
kubectl create namespace deployment-config

# 部署应用
kubectl apply -f k8s/
```

### 3. 云平台部署

- **AWS ECS/Fargate**
- **Google Cloud Run**
- **Azure Container Instances**

## 故障排除

### 常见问题

1. **应用无法启动**
   ```bash
   # 检查日志
   docker-compose logs web
   
   # 检查配置
   python -c "from config import settings; print(settings.validate())"
   ```

2. **数据库连接失败**
   ```bash
   # 检查数据库状态
   docker-compose ps db
   
   # 测试连接
   docker-compose exec db psql -U postgres -d deployment_config
   ```

3. **健康检查失败**
   ```bash
   # 手动测试健康检查
   curl http://localhost:8000/health
   
   # 检查容器状态
   docker ps
   ```

## 性能优化

- 使用多进程部署（Gunicorn/Uvicorn workers）
- 配置数据库连接池
- 启用Redis缓存
- 使用CDN加速静态资源
- 配置Nginx缓存和压缩

## 贡献指南

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 创建Pull Request

## 许可证

MIT License

## 支持

如有问题，请创建Issue或联系维护者。