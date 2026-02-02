#!/usr/bin/env python3
"""
依赖管理示例

这个脚本演示了Python项目中的依赖管理，包括：
1. 读取和解析requirements.txt
2. 检查依赖版本
3. 生成依赖报告
4. 依赖安全检查

运行方式：
python example2_dependency_management.py
"""

import sys
import subprocess
import re
from pathlib import Path
from typing import List, Dict, Tuple, Optional
import json


class DependencyManager:
    """依赖管理器"""
    
    def __init__(self):
        self.requirements_file = "requirements.txt"
        self.installed_packages = self._get_installed_packages()
    
    def _get_installed_packages(self) -> Dict[str, str]:
        """获取已安装的包及其版本"""
        packages = {}
        try:
            result = subprocess.run(
                [sys.executable, '-m', 'pip', 'list', '--format=json'],
                capture_output=True,
                text=True,
                check=True
            )
            
            package_list = json.loads(result.stdout)
            for package in package_list:
                packages[package['name'].lower()] = package['version']
                
        except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
            print(f"获取已安装包列表失败: {e}")
        
        return packages
    
    def parse_requirements(self, requirements_file: str = None) -> List[Dict]:
        """解析requirements.txt文件"""
        if requirements_file is None:
            requirements_file = self.requirements_file
        
        requirements = []
        req_path = Path(requirements_file)
        
        if not req_path.exists():
            print(f"Requirements文件不存在: {requirements_file}")
            return requirements
        
        print(f"解析requirements文件: {requirements_file}")
        
        with open(req_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                # 跳过空行和注释
                if not line or line.startswith('#'):
                    continue
                
                # 解析包名和版本要求
                req_info = self._parse_requirement_line(line, line_num)
                if req_info:
                    requirements.append(req_info)
        
        return requirements
    
    def _parse_requirement_line(self, line: str, line_num: int) -> Optional[Dict]:
        """解析单行requirement"""
        # 简单的正则表达式匹配包名和版本
        patterns = [
            r'^([a-zA-Z0-9_-]+)\[([^\]]+)\]([><=!]+)([0-9.]+)$',  # package[extra]>=1.0.0
            r'^([a-zA-Z0-9_-]+)([><=!]+)([0-9.]+)$',              # package>=1.0.0
            r'^([a-zA-Z0-9_-]+)\[([^\]]+)\]$',                    # package[extra]
            r'^([a-zA-Z0-9_-]+)$'                                 # package
        ]
        
        for pattern in patterns:
            match = re.match(pattern, line)
            if match:
                groups = match.groups()
                
                req_info = {
                    'line_number': line_num,
                    'raw_line': line,
                    'package': groups[0].lower(),
                    'extras': None,
                    'operator': None,
                    'version': None
                }
                
                if len(groups) >= 2 and groups[1] and not groups[1].startswith('>'):
                    req_info['extras'] = groups[1]
                
                if len(groups) >= 3 and groups[-2] and groups[-2].startswith(('>', '<', '=', '!')):
                    req_info['operator'] = groups[-2]
                    req_info['version'] = groups[-1]
                elif len(groups) >= 3 and groups[1] and groups[1].startswith(('>', '<', '=', '!')):
                    req_info['operator'] = groups[1]
                    req_info['version'] = groups[2]
                
                return req_info
        
        print(f"警告: 无法解析第{line_num}行: {line}")
        return None
    
    def check_dependencies(self, requirements: List[Dict]) -> Dict:
        """检查依赖状态"""
        print("\n=== 依赖检查报告 ===")
        
        report = {
            'total': len(requirements),
            'installed': 0,
            'missing': 0,
            'version_mismatch': 0,
            'details': []
        }
        
        for req in requirements:
            package_name = req['package']
            required_version = req['version']
            operator = req['operator']
            
            detail = {
                'package': package_name,
                'required': f"{operator}{required_version}" if operator and required_version else "any",
                'installed': None,
                'status': 'unknown'
            }
            
            if package_name in self.installed_packages:
                installed_version = self.installed_packages[package_name]
                detail['installed'] = installed_version
                
                if required_version and operator:
                    if self._check_version_compatibility(installed_version, operator, required_version):
                        detail['status'] = 'ok'
                        report['installed'] += 1
                    else:
                        detail['status'] = 'version_mismatch'
                        report['version_mismatch'] += 1
                else:
                    detail['status'] = 'ok'
                    report['installed'] += 1
            else:
                detail['status'] = 'missing'
                report['missing'] += 1
            
            report['details'].append(detail)
        
        return report
    
    def _check_version_compatibility(self, installed: str, operator: str, required: str) -> bool:
        """检查版本兼容性（简化版本）"""
        try:
            # 简单的版本比较，实际项目中应使用packaging库
            installed_parts = [int(x) for x in installed.split('.')]
            required_parts = [int(x) for x in required.split('.')]
            
            # 补齐版本号长度
            max_len = max(len(installed_parts), len(required_parts))
            installed_parts.extend([0] * (max_len - len(installed_parts)))
            required_parts.extend([0] * (max_len - len(required_parts)))
            
            if operator == '>=':
                return installed_parts >= required_parts
            elif operator == '>':
                return installed_parts > required_parts
            elif operator == '<=':
                return installed_parts <= required_parts
            elif operator == '<':
                return installed_parts < required_parts
            elif operator == '==':
                return installed_parts == required_parts
            elif operator == '!=':
                return installed_parts != required_parts
            
        except ValueError:
            # 如果版本号包含非数字字符，简单比较字符串
            if operator == '>=':
                return installed >= required
            elif operator == '==':
                return installed == required
            elif operator == '!=':
                return installed != required
        
        return True  # 默认认为兼容
    
    def print_dependency_report(self, report: Dict):
        """打印依赖报告"""
        print(f"\n总计: {report['total']} 个依赖")
        print(f"已安装: {report['installed']}")
        print(f"缺失: {report['missing']}")
        print(f"版本不匹配: {report['version_mismatch']}")
        
        if report['details']:
            print("\n详细信息:")
            print(f"{'包名':<20} {'要求版本':<15} {'已安装版本':<15} {'状态':<10}")
            print("-" * 65)
            
            for detail in report['details']:
                status_symbol = {
                    'ok': '✓',
                    'missing': '✗',
                    'version_mismatch': '⚠',
                    'unknown': '?'
                }.get(detail['status'], '?')
                
                installed_version = detail['installed'] or 'N/A'
                
                print(f"{detail['package']:<20} {detail['required']:<15} "
                      f"{installed_version:<15} {status_symbol} {detail['status']}")
    
    def generate_requirements_template(self):
        """生成requirements.txt模板"""
        template = """# Python后端项目依赖模板
# 
# 核心运行时依赖
fastapi>=0.100.0                # 现代Web框架
uvicorn[standard]>=0.20.0       # ASGI服务器
sqlalchemy>=2.0.0               # SQL工具包和ORM
alembic>=1.10.0                 # 数据库迁移工具
pydantic>=2.0.0                 # 数据验证和设置
python-dotenv>=1.0.0            # 环境变量加载

# 认证和安全
python-jose[cryptography]>=3.3.0  # JWT令牌处理
passlib[bcrypt]>=1.7.4             # 密码哈希

# 数据库驱动
psycopg2-binary>=2.9.0          # PostgreSQL适配器
aiosqlite>=0.19.0               # 异步SQLite适配器

# HTTP客户端和工具
httpx>=0.24.0                   # HTTP客户端
python-multipart>=0.0.6         # 表单数据解析

# 开发和测试依赖（可选，也可以放在requirements-dev.txt中）
pytest>=7.0.0                   # 测试框架
pytest-cov>=4.0.0              # 测试覆盖率
black>=22.0.0                   # 代码格式化
flake8>=5.0.0                   # 代码检查
mypy>=1.0.0                     # 静态类型检查

# 实用工具
rich>=13.0.0                    # 富文本和美观格式化
click>=8.0.0                    # CLI框架
"""
        
        template_path = Path("requirements_template.txt")
        with open(template_path, 'w', encoding='utf-8') as f:
            f.write(template)
        
        print(f"已生成requirements模板: {template_path}")
        return template_path


def demonstrate_poetry_config():
    """演示Poetry配置"""
    print("\n=== Poetry配置示例 ===")
    
    pyproject_template = """[tool.poetry]
name = "my-backend-project"
version = "0.1.0"
description = "Python后端项目"
authors = ["Your Name <your.email@example.com>"]
readme = "README.md"

[tool.poetry.dependencies]
python = "^3.8"
fastapi = "^0.100.0"
uvicorn = {extras = ["standard"], version = "^0.20.0"}
sqlalchemy = "^2.0.0"
pydantic = "^2.0.0"
python-dotenv = "^1.0.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.0.0"
pytest-cov = "^4.0.0"
black = "^22.0.0"
flake8 = "^5.0.0"
mypy = "^1.0.0"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
"""
    
    print("pyproject.toml示例:")
    print(pyproject_template)
    
    print("Poetry常用命令:")
    commands = [
        "poetry init                    # 初始化项目",
        "poetry add fastapi             # 添加依赖",
        "poetry add pytest --group dev  # 添加开发依赖",
        "poetry install                 # 安装所有依赖",
        "poetry update                  # 更新依赖",
        "poetry show                    # 显示依赖",
        "poetry shell                   # 激活虚拟环境",
        "poetry run python main.py      # 在环境中运行命令"
    ]
    
    for command in commands:
        print(f"  {command}")


def main():
    """主函数"""
    print("Python依赖管理示例")
    print("=" * 50)
    
    # 创建依赖管理器
    dep_manager = DependencyManager()
    
    # 生成requirements模板
    dep_manager.generate_requirements_template()
    
    # 解析requirements文件
    requirements = dep_manager.parse_requirements("requirements.txt")
    
    if requirements:
        print(f"\n找到 {len(requirements)} 个依赖:")
        for req in requirements[:5]:  # 只显示前5个
            print(f"  {req['package']}: {req.get('operator', '')}{req.get('version', 'any')}")
        if len(requirements) > 5:
            print(f"  ... 还有 {len(requirements) - 5} 个依赖")
        
        # 检查依赖状态
        report = dep_manager.check_dependencies(requirements)
        dep_manager.print_dependency_report(report)
    else:
        print("\n未找到有效的requirements.txt文件")
    
    # 演示Poetry配置
    demonstrate_poetry_config()
    
    print("\n=== 依赖管理最佳实践 ===")
    best_practices = [
        "1. 使用虚拟环境隔离项目依赖",
        "2. 固定依赖版本以确保可重现性",
        "3. 区分运行时依赖和开发依赖",
        "4. 定期更新依赖以获取安全补丁",
        "5. 使用依赖扫描工具检查安全漏洞",
        "6. 考虑使用Poetry或pipenv等现代工具",
        "7. 在CI/CD中缓存依赖以加速构建",
        "8. 文档化特殊依赖的安装要求"
    ]
    
    for practice in best_practices:
        print(f"  {practice}")
    
    print("\n示例运行完成！")


if __name__ == "__main__":
    main()