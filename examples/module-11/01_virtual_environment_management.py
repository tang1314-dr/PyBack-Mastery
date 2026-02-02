#!/usr/bin/env python3
"""
虚拟环境管理示例

演示如何在Python中检查和管理虚拟环境状态。
"""

import sys
import os
import subprocess
import venv
from pathlib import Path


def check_virtual_environment():
    """检查当前虚拟环境状态"""
    print("=== 虚拟环境状态检查 ===")
    
    # 检查是否在虚拟环境中
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    
    print(f"Python可执行文件路径: {sys.executable}")
    print(f"Python版本: {sys.version.split()[0]}")
    print(f"是否在虚拟环境中: {'是' if in_venv else '否'}")
    
    if in_venv:
        print(f"虚拟环境路径: {sys.prefix}")
    
    # 检查环境变量
    venv_path = os.environ.get('VIRTUAL_ENV')
    if venv_path:
        print(f"VIRTUAL_ENV环境变量: {venv_path}")


def demonstrate_venv_creation():
    """演示虚拟环境创建"""
    print("\n=== 虚拟环境创建演示 ===")
    
    demo_env_path = Path("demo_venv")
    
    if demo_env_path.exists():
        print(f"演示环境已存在: {demo_env_path}")
        return
    
    try:
        print(f"创建虚拟环境: {demo_env_path}")
        venv.create(demo_env_path, with_pip=True)
        print("✅ 虚拟环境创建成功")
        
        # 显示激活命令
        if os.name == 'nt':  # Windows
            activate_cmd = f"{demo_env_path}\\Scripts\\activate"
        else:  # Unix/Linux/Mac
            activate_cmd = f"source {demo_env_path}/bin/activate"
        
        print(f"激活命令: {activate_cmd}")
        
    except Exception as e:
        print(f"❌ 创建失败: {e}")


def show_pip_info():
    """显示pip信息"""
    print("\n=== pip信息 ===")
    
    try:
        # 获取pip版本
        result = subprocess.run(
            [sys.executable, '-m', 'pip', '--version'],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"pip版本: {result.stdout.strip()}")
        
        # 显示已安装包数量
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'list'],
            capture_output=True,
            text=True,
            check=True
        )
        package_count = len(result.stdout.strip().split('\n')) - 2  # 减去标题行
        print(f"已安装包数量: {package_count}")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 获取pip信息失败: {e}")


def main():
    """主函数"""
    print("虚拟环境管理示例")
    print("=" * 40)
    
    check_virtual_environment()
    show_pip_info()
    
    # 询问是否创建演示环境
    response = input("\n是否创建演示虚拟环境？(y/n): ").lower().strip()
    if response == 'y':
        demonstrate_venv_creation()
    
    print("\n虚拟环境管理最佳实践:")
    print("1. 为每个项目创建独立的虚拟环境")
    print("2. 使用requirements.txt管理依赖")
    print("3. 将虚拟环境目录添加到.gitignore")
    print("4. 定期更新pip和依赖包")


if __name__ == "__main__":
    main()