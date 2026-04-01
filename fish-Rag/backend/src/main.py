"""FastAPI 应用入口"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.router import chat, document, rag
from src.config import HOST, PORT

app = FastAPI(
    title="Fish-RAG",
    description="最简AI对话+RAG系统",
    version="0.1.0",
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router)
app.include_router(document.router)
app.include_router(rag.router)


@app.get("/")
async def root():
    return {"message": "Fish-RAG API", "docs": "/docs"}


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)


def main():
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT)
