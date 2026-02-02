#!/usr/bin/env python3
"""
Python后端学习计划 - CLI入口点

这是一个便捷的CLI入口点，可以直接运行学习计划管理工具。

使用方法:
    python cli.py list                    # 列出所有模块
    python cli.py show module-01          # 显示模块详情
    python cli.py progress                # 显示学习进度
    python cli.py start module-01         # 开始学习模块
    python cli.py complete module-01      # 标记模块完成
    python cli.py examples module-01      # 列出模块的代码示例
    python cli.py run module-01           # 运行模块的所有代码示例
    python cli.py projects module-01      # 列出模块的练习项目
"""

if __name__ == "__main__":
    from src.cli.main import main
    main()