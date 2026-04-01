# Phase 1：FastAPI 基础 + 聊天接口

## 阶段目标

1. 理解 FastAPI 框架核心概念（路由、依赖注入、响应模型）
2. 理解流式响应（SSE/Server-Sent Events）原理
3. 能够开发一个简单的聊天 API 接口
4. 理解语析项目后端代码组织方式

## 学习内容

### 1.1 FastAPI 核心概念

**最小 FastAPI 应用**

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello Yuxi"}

@app.post("/chat")
async def chat(message: str):
    return {"reply": f"收到: {message}"}
```

**关键概念：**

| 概念 | 说明 | 语析中的应用 |
|------|------|---------------|
| `FastAPI()` | 应用实例 | `backend/server/main.py` |
| `@app.post/get` | 路由装饰器 | API 端点定义 |
| `async def` | 异步函数 | 并发处理 |
| `pydantic` | 数据验证 | 请求/响应模型 |
| `StreamingResponse` | 流式响应 | LLM 对话流式输出 |

### 1.2 流式响应原理

RAG 应用中，LLM 返回是逐 token 生成的，需要流式输出：

```python
from fastapi import StreamingResponse
import asyncio

async def generate():
    for token in ["你", "好", "，", "有", "什", "么", "？"]:
        yield f"data: {token}\n\n"
        await asyncio.sleep(0.1)

@app.get("/stream")
async def stream_chat():
    return StreamingResponse(generate(), media_type="text/event-stream")
```

**SSE 格式说明：**
- `data: 内容\n\n` 是 SSE 标准格式
- 前端通过 `EventSource` 或 `fetch` 读取流

### 1.3 语析后端代码结构

```
backend/package/yuxi/
├── main.py              # 应用入口
├── agents/              # 智能体核心
│   ├── graph/           # LangGraph 图定义
│   └── nodes/           # 图节点
├── knowledge/           # 知识库模块
│   ├── parser/          # 文档解析
│   ├── chunk/           # 文本分块
│   └── retrieval/        # 检索
├── services/            # 业务逻辑层
│   ├── chat_service.py  # 聊天服务
│   └── rag_service.py   # RAG 服务
└── repositories/        # 数据访问层
```

### 1.4 聊天 API 分析

找到并阅读以下文件，理解聊天接口的实现：

1. `backend/package/yuxi/services/chat_service.py` - 聊天服务
2. `backend/server/routes/chat.py` - 聊天路由（如存在）

**思考问题：**
- 聊天请求的数据模型是什么？
- 流式响应是如何实现的？
- 如何集成 LangGraph 的？

## 实践任务

- [ ] 用 FastAPI 实现一个简单的聊天 API
- [ ] 实现流式响应（输出中文单词）
- [ ] 阅读语析的聊天服务代码，理解其实现方式

---

## 下一步

进入 [Phase 2：RAG 核心 - 文档解析 + Embedding](./Phase-02-RAG-Document-Embedding.md)

---

## 扩展学习

- [FastAPI 官方文档](https://fastapi.tiangolo.com/zh/tutorial/)
- [SSE 流式响应详解](https://developer.mozilla.org/zh-CN/docs/Web/API/Server-sent_events)
