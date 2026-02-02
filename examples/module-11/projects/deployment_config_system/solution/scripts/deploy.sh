#!/bin/bash
# 部署脚本

set -e  # 遇到错误时退出

echo "=== 部署配置系统部署脚本 ==="

# 默认环境
ENVIRONMENT=${1:-production}
echo "部署环境: $ENVIRONMENT"

# 检查Docker是否安装
if ! command -v docker &> /dev/null; then
    echo "错误: Docker未安装"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "错误: Docker Compose未安装"
    exit 1
fi

# 设置环境变量
export ENVIRONMENT=$ENVIRONMENT

# 构建镜像
echo "构建Docker镜像..."
docker-compose build

# 停止现有服务
echo "停止现有服务..."
docker-compose down

# 启动服务
echo "启动服务..."
if [ "$ENVIRONMENT" = "development" ]; then
    docker-compose up -d
else
    docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
fi

# 等待服务启动
echo "等待服务启动..."
sleep 10

# 健康检查
echo "执行健康检查..."
max_attempts=30
attempt=1

while [ $attempt -le $max_attempts ]; do
    if curl -f http://localhost:8000/health > /dev/null 2>&1; then
        echo "✅ 应用健康检查通过"
        break
    else
        echo "等待应用启动... ($attempt/$max_attempts)"
        sleep 2
        ((attempt++))
    fi
done

if [ $attempt -gt $max_attempts ]; then
    echo "❌ 应用启动失败"
    echo "查看日志:"
    docker-compose logs web
    exit 1
fi

# 显示服务状态
echo "服务状态:"
docker-compose ps

echo "=== 部署完成 ==="
echo "应用地址: http://localhost:8000"
echo "健康检查: http://localhost:8000/health"
echo "API文档: http://localhost:8000/docs"

# 显示有用的命令
echo ""
echo "有用的命令:"
echo "  查看日志: docker-compose logs -f web"
echo "  进入容器: docker-compose exec web bash"
echo "  停止服务: docker-compose down"
echo "  重启服务: docker-compose restart web"