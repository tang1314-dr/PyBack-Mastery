#!/usr/bin/env python3
"""
虚拟环境管理示例

这个脚本演示了如何在Python中检查和管理虚拟环境。
虽然虚拟环境通常通过命令行创建，但我们可以通过代码检查环境状态。

运行方式：
python example1_virtual_env_setup.py
"""

import sys
import os
import subprocess
import venv
from pathlib import Path


def check_virtual_env():
    """检查当前是否在虚拟环境中"""
    print("=== 虚拟环境状态检查 ===")
    
    # 检查是否在虚拟环境中
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    
    print(f"当前Python路径: {sys.executable}")
    print(f"Python版本: {sys.version}")
    print(f"是否在虚拟环境中: {'是' if in_venv else '否'}")
    
    if in_venv:
        print(f"虚拟环境路径: {sys.prefix}")
        if hasattr(sys, 'base_prefix'):
            print(f"基础Python路径: {sys.base_prefix}")
    
    # 检查VIRTUAL_ENV环境变量
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        print(f"VIRTUAL_ENV环境变量: {venv_path}")
    
    print()


def list_installed_packages():
    """列出当前环境中安装的包"""
    print("=== 已安装的包 ===")
    
    try:
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'list'],
            capture_output=True,
            text=True,
            check=True
        )
        print(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"获取包列表失败: {e}")
    
    print()


def create_virtual_env_programmatically():
    """通过代码创建虚拟环境（演示用）"""
    print("=== 创建虚拟环境示例 ===")
    
    # 定义虚拟环境路径
    venv_path = Path("demo_venv")
    
    if venv_path.exists():
        print(f"虚拟环境 {venv_path} 已存在")
        return
    
    try:
        print(f"正在创建虚拟环境: {venv_path}")
        
        # 创建虚拟环境
        venv.create(venv_path, with_pip=True)
        
        print(f"虚拟环境创建成功: {venv_path.absolute()}")
        print("\n激活命令:")
        
        if os.name == 'nt':  # Windows
            print(f"  {venv_path}\\Scripts\\activate")
        else:  # Unix/Linux/Mac
            print(f"  source {venv_path}/bin/activate")
        
        print(f"\n停用命令:")
        print("  deactivate")
        
    except Exception as e:
        print(f"创建虚拟环境失败: {e}")
    
    print()


def show_environment_info():
    """显示环境信息"""
    print("=== 环境信息 ===")
    
    print(f"操作系统: {os.name}")
    print(f"平台: {sys.platform}")
    print(f"Python路径: {sys.path[:3]}...")  # 只显示前3个路径
    
    # 显示重要的环境变量
    important_vars = ['PATH', 'PYTHONPATH', 'VIRTUAL_ENV', 'CONDA_DEFAULT_ENV']
    
    print("\n重要环境变量:")
    for var in important_vars:
        value = os.environ.get(var)
        if value:
            # 如果路径太长，只显示前100个字符
            display_value = value[:100] + "..." if len(value) > 100 else value
            print(f"  {var}: {display_value}")
        else:
            print(f"  {var}: 未设置")
    
    print()


def demonstrate_pip_commands():
    """演示pip命令的使用"""
    print("=== pip命令示例 ===")
    
    commands = [
        ("检查pip版本", [sys.executable, '-m', 'pip', '--version']),
        ("列出已安装包", [sys.executable, '-m', 'pip', 'list']),
        ("显示包信息", [sys.executable, '-m', 'pip', 'show', 'pip']),
    ]
    
    for description, command in commands:
        print(f"\n{description}:")
        print(f"命令: {' '.join(command)}")
        
        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                check=True,
                timeout=10
            )
            # 只显示前5行输出
            lines = result.stdout.strip().split('\n')[:5]
            for line in lines:
                print(f"  {line}")
            if len(result.stdout.strip().split('\n')) > 5:
                print("  ...")
                
        except subprocess.CalledProcessError as e:
            print(f"  命令执行失败: {e}")
        except subprocess.TimeoutExpired:
            print("  命令执行超时")
    
    print()


def show_best_practices():
    """显示虚拟环境最佳实践"""
    print("=== 虚拟环境最佳实践 ===")
    
    practices = [
        "1. 为每个项目创建独立的虚拟环境",
        "2. 使用描述性的环境名称",
        "3. 将虚拟环境目录添加到.gitignore",
        "4. 使用requirements.txt管理依赖",
        "5. 定期更新pip和setuptools",
        "6. 在激活环境后安装依赖",
        "7. 使用pip freeze生成requirements.txt",
        "8. 考虑使用Poetry或pipenv等现代工具"
    ]
    
    for practice in practices:
        print(f"  {practice}")
    
    print("\n常用命令:")
    commands = [
        "python -m venv myenv          # 创建虚拟环境",
        "source myenv/bin/activate     # 激活环境 (Unix)",
        "myenv\\Scripts\\activate        # 激活环境 (Windows)",
        "pip install -r requirements.txt  # 安装依赖",
        "pip freeze > requirements.txt    # 导出依赖",
        "deactivate                    # 停用环境"
    ]
    
    for command in commands:
        print(f"  {command}")
    
    print()


def main():
    """主函数"""
    print("Python虚拟环境管理示例")
    print("=" * 50)
    
    # 检查当前虚拟环境状态
    check_virtual_env()
    
    # 显示环境信息
    show_environment_info()
    
    # 列出已安装的包
    list_installed_packages()
    
    # 演示pip命令
    demonstrate_pip_commands()
    
    # 创建虚拟环境示例（可选）
    user_input = input("是否创建演示用的虚拟环境？(y/n): ").lower().strip()
    if user_input == 'y':
        create_virtual_env_programmatically()
    
    # 显示最佳实践
    show_best_practices()
    
    print("示例运行完成！")


if __name__ == "__main__":
    main()