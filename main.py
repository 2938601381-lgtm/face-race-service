"""
推理服务主入口（FastAPI）
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.v1.routes import router

app = FastAPI(
    title="人脸种族识别服务",
    description="基于深度学习的实时人脸种族识别 API",
    version="1.0.0"
)

# 允许跨域（如果需要前端调用）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(router)


@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "人脸种族识别服务",
        "docs": "/docs",
        "health": "/api/v1/face/health"
    }


if __name__ == "__main__":
    import uvicorn
    from ..core.config import load_config
    
    cfg = load_config()
    infer_cfg = cfg.get("inference", {})
    host = infer_cfg.get("host", "0.0.0.0")
    port = int(infer_cfg.get("port", 8000))
    
    uvicorn.run(app, host=host, port=port)

