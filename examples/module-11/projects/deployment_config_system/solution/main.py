#!/usr/bin/env python3
"""
部署配置系统 - 完整实现

这是一个完整的FastAPI应用，演示了部署配置的最佳实践。
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import logging
import time
import os
from datetime import datetime
from typing import Dict, Any

# 导入配置
from config import settings
from logging_config import setup_logging

# 设置日志
logger = setup_logging(settings.log_level, settings.log_file)

# 创建FastAPI应用实例
app = FastAPI(
    title="部署配置系统",
    description="演示部署配置的示例API",
    version="1.0.0",
    debug=settings.debug
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境中应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class HealthResponse(BaseModel):
    """健康检查响应模型"""
    status: str
    timestamp: str
    version: str
    environment: str


class InfoResponse(BaseModel):
    """应用信息响应模型"""
    app_name: str
    version: str
    environment: str
    debug: bool
    database_url: str
    redis_url: str


# 请求日志中间件
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """记录HTTP请求日志"""
    start_time = time.time()
    
    # 记录请求开始
    logger.info(f"Request started: {request.method} {request.url}")
    
    response = await call_next(request)
    
    # 记录请求完成
    process_time = time.time() - start_time
    logger.info(
        f"Request completed: {request.method} {request.url} "
        f"- Status: {response.status_code} - Time: {process_time:.3f}s"
    )
    
    return response


@app.get("/")
async def root() -> Dict[str, Any]:
    """根端点"""
    return {
        "message": "欢迎使用部署配置系统API",
        "version": "1.0.0",
        "environment": settings.environment,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """健康检查端点"""
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        version="1.0.0",
        environment=settings.environment
    )


@app.get("/info", response_model=InfoResponse)
async def app_info() -> InfoResponse:
    """应用信息端点"""
    return InfoResponse(
        app_name=settings.app_name,
        version="1.0.0",
        environment=settings.environment,
        debug=settings.debug,
        database_url=settings.database_url,
        redis_url=settings.redis_url
    )


@app.get("/config")
async def get_config() -> Dict[str, Any]:
    """获取应用配置（隐藏敏感信息）"""
    return {
        "app_name": settings.app_name,
        "environment": settings.environment,
        "debug": settings.debug,
        "host": settings.host,
        "port": settings.port,
        "log_level": settings.log_level,
        "database_url": "***HIDDEN***",
        "redis_url": settings.redis_url,
        "secret_key": "***HIDDEN***"
    }


@app.on_event("startup")
async def startup_event():
    """应用启动时执行"""
    logger.info(f"应用启动: {settings.app_name}")
    logger.info(f"环境: {settings.environment}")
    logger.info(f"调试模式: {settings.debug}")
    
    # 验证配置
    errors = settings.validate()
    if errors:
        logger.warning("配置验证警告:")
        for error in errors:
            logger.warning(f"  - {error}")


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时执行"""
    logger.info("应用正在关闭...")


if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"启动应用: {settings.host}:{settings.port}")
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level=settings.log_level.lower(),
        reload=settings.debug
    )