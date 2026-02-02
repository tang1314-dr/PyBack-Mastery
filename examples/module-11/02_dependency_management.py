#!/usr/bin/env python3
"""
依赖管理示例

演示Python项目中的依赖管理，包括requirements.txt的使用。
"""

import sys
import subprocess
import json
from pathlib import Path
from typing import Dict, List


def create_requirements_example():
    """创建requirements.txt示例"""
    print("=== 创建requirements.txt示例 ===")
    
    requirements_content = """# Web框架
fastapi>=0.100.0
uvicorn[standard]>=0.20.0

# 数据处理
pydantic>=2.0.0
sqlalchemy>=2.0.0

# 工具库
python-dotenv>=1.0.0
requests>=2.28.0

# 开发依赖
pytest>=7.0.0
black>=22.0.0
"""
    
    requirements_file = Path("example_requirements.txt")
    with open(requirements_file, 'w', encoding='utf-8') as f:
        f.write(requirements_content)
    
    print(f"✅ 创建示例文件: {requirements_file}")
    return requirements_file


def parse_requirements(requirements_file: Path) -> List[Dict]:
    """解析requirements.txt文件"""
    print(f"\n=== 解析 {requirements_file} ===")
    
    if not requirements_file.exists():
        print(f"❌ 文件不存在: {requirements_file}")
        return []
    
    packages = []
    with open(requirements_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            
            # 跳过空行和注释
            if not line or line.startswith('#'):
                continue
            
            # 简单解析包名和版本
            if '>=' in line:
                package, version = line.split('>=', 1)
                packages.append({
                    'name': package.strip(),
                    'version': version.strip(),
                    'operator': '>=',
                    'line': line_num
                })
            elif '==' in line:
                package, version = line.split('==', 1)
                packages.append({
                    'name': package.strip(),
                    'version': version.strip(),
                    'operator': '==',
                    'line': line_num
                })
            else:
                packages.append({
                    'name': line.strip(),
                    'version': None,
                    'operator': None,
                    'line': line_num
                })
    
    print(f"解析到 {len(packages)} 个依赖包:")
    for pkg in packages:
        version_info = f"{pkg['operator']}{pkg['version']}" if pkg['version'] else "任意版本"
        print(f"  {pkg['name']}: {version_info}")
    
    return packages


def get_installed_packages() -> Dict[str, str]:
    """获取已安装的包列表"""
    print("\n=== 获取已安装包列表 ===")
    
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'list', '--format=json'],
            capture_output=True,
            text=True,
            check=True
        )
        
        packages = json.loads(result.stdout)
        installed = {pkg['name'].lower(): pkg['version'] for pkg in packages}
        
        print(f"已安装 {len(installed)} 个包")
        return installed
        
    except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
        print(f"❌ 获取包列表失败: {e}")
        return {}


def check_dependencies(requirements: List[Dict], installed: Dict[str, str]):
    """检查依赖状态"""
    print("\n=== 依赖状态检查 ===")
    
    missing = []
    installed_count = 0
    
    for req in requirements:
        package_name = req['name'].lower()
        
        if package_name in installed:
            installed_version = installed[package_name]
            print(f"✅ {req['name']}: {installed_version} (已安装)")
            installed_count += 1
        else:
            print(f"❌ {req['name']}: 未安装")
            missing.append(req['name'])
    
    print(f"\n总结:")
    print(f"  已安装: {installed_count}/{len(requirements)}")
    print(f"  缺失: {len(missing)}")
    
    if missing:
        print(f"  缺失的包: {', '.join(missing)}")


def demonstrate_poetry_config():
    """演示Poetry配置"""
    print("\n=== Poetry配置示例 ===")
    
    pyproject_content = """[tool.poetry]
name = "my-project"
version = "0.1.0"
description = "示例项目"
authors = ["Your Name <you@example.com>"]

[tool.poetry.dependencies]
python = "^3.8"
fastapi = "^0.100.0"
uvicorn = {extras = ["standard"], version = "^0.20.0"}

[tool.poetry.group.dev.dependencies]
pytest = "^7.0.0"
black = "^22.0.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
"""
    
    print("pyproject.toml示例:")
    print(pyproject_content)
    
    print("Poetry常用命令:")
    commands = [
        "poetry init                 # 初始化项目",
        "poetry add fastapi          # 添加依赖",
        "poetry add pytest --group dev  # 添加开发依赖",
        "poetry install              # 安装依赖",
        "poetry shell                # 激活环境"
    ]
    
    for cmd in commands:
        print(f"  {cmd}")


def main():
    """主函数"""
    print("Python依赖管理示例")
    print("=" * 40)
    
    # 创建示例requirements文件
    req_file = create_requirements_example()
    
    # 解析requirements文件
    requirements = parse_requirements(req_file)
    
    # 获取已安装包
    installed = get_installed_packages()
    
    # 检查依赖状态
    if requirements and installed:
        check_dependencies(requirements, installed)
    
    # 演示Poetry配置
    demonstrate_poetry_config()
    
    print("\n依赖管理最佳实践:")
    print("1. 使用虚拟环境隔离项目依赖")
    print("2. 固定依赖版本确保可重现性")
    print("3. 区分运行时依赖和开发依赖")
    print("4. 定期更新依赖获取安全补丁")
    print("5. 考虑使用Poetry等现代工具")


if __name__ == "__main__":
    main()