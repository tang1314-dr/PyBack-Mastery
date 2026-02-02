#!/bin/bash
# 环境设置脚本

set -e  # 遇到错误时退出

echo "=== 部署配置系统环境设置 ==="

# 检查Python版本
echo "检查Python版本..."
python3 --version

# 创建虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "升级pip..."
pip install --upgrade pip

# 安装依赖
echo "安装生产依赖..."
pip install -r requirements.txt

# 安装开发依赖（如果存在）
if [ -f "requirements-dev.txt" ]; then
    echo "安装开发依赖..."
    pip install -r requirements-dev.txt
fi

# 创建必要的目录
echo "创建目录结构..."
mkdir -p logs
mkdir -p data

# 复制环境变量模板
if [ ! -f ".env" ] && [ -f ".env.example" ]; then
    echo "复制环境变量模板..."
    cp .env.example .env
    echo "请编辑 .env 文件设置正确的配置值"
fi

# 检查配置
echo "验证配置..."
python -c "from config import settings; errors = settings.validate(); print('配置验证:', '通过' if not errors else errors)"

echo "=== 环境设置完成 ==="
echo "运行应用: python main.py"
echo "或使用uvicorn: uvicorn main:app --reload"