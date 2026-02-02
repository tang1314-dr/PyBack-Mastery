"""
完整的认证API系统 - 主程序文件

这是项目的入口文件，你需要在这里创建FastAPI应用并配置路由。

TODO: 实现以下功能
1. 创建FastAPI应用实例
2. 配置CORS中间件
3. 包含各个路由模块
4. 配置API文档
5. 添加健康检查端点
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# TODO: 导入路由模块
# from routers import auth, users, posts

# TODO: 导入数据库配置
# from core.database import engine, Base

# TODO: 创建数据库表
# Base.metadata.create_all(bind=engine)

# TODO: 创建FastAPI应用
app = FastAPI(
    title="认证API系统",
    description="完整的用户认证和授权系统",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# TODO: 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境中应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# TODO: 包含路由
# app.include_router(auth.router, prefix="/auth", tags=["认证"])
# app.include_router(users.router, prefix="/users", tags=["用户管理"])
# app.include_router(posts.router, prefix="/posts", tags=["文章管理"])

@app.get("/")
async def root():
    """API根路径"""
    return {
        "message": "认证API系统",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)