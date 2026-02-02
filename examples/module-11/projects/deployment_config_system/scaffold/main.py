#!/usr/bin/env python3
"""
部署配置系统 - 练习项目脚手架

TODO: 实现一个完整的FastAPI应用，包含以下功能：
1. 基本的API端点
2. 环境变量配置管理
3. 健康检查功能
4. 日志记录
5. Docker容器化支持
"""

from fastapi import FastAPI
from datetime import datetime

# TODO: 导入配置管理模块
# from config import settings

# TODO: 设置日志记录
# import logging

# 创建FastAPI应用实例
app = FastAPI(
    title="部署配置系统",
    description="演示部署配置的示例API",
    version="1.0.0"
)

# TODO: 添加CORS中间件

# TODO: 添加请求日志中间件

@app.get("/")
async def root():
    """根端点 - TODO: 返回应用信息"""
    return {
        "message": "欢迎使用部署配置系统API",
        "version": "1.0.0",
        "timestamp": datetime.utcnow().isoformat()
    }

# TODO: 实现健康检查端点
# @app.get("/health")
# async def health_check():
#     pass

# TODO: 实现应用信息端点
# @app.get("/info")
# async def app_info():
#     pass

# TODO: 实现配置信息端点（隐藏敏感信息）
# @app.get("/config")
# async def get_config():
#     pass

# TODO: 添加启动和关闭事件处理器
# @app.on_event("startup")
# async def startup_event():
#     pass

# @app.on_event("shutdown")
# async def shutdown_event():
#     pass

if __name__ == "__main__":
    import uvicorn
    
    # TODO: 使用配置中的host和port
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info",
        reload=True
    )