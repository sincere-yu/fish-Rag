# Fish-RAG 代码结构解析

## 项目概述

Fish-RAG 是一个最简 AI 对话 + RAG 系统，用于学习 FastAPI、RAG、LangGraph 等技术。

**技术栈：**
- FastAPI：Web 框架
- OpenAI SDK：调用 LLM（白山智算 API）
- Pydantic：数据验证
- SSE：流式响应

---

## 模块关系图

```
请求流程:
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│  Client                                                     │
│    │                                                       │
│    │ HTTP POST /chat/                                       │
│    │ JSON: { messages, model, stream }                     │
│    ▼                                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ src/main.py                                         │   │
│  │  - FastAPI app                                      │   │
│  │  - CORS 中间件                                       │   │
│  │  - 路由注册 (include_router)                         │   │
│  └─────────────────────────────────────────────────────┘   │
│    │                                                       │
│    ▼                                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ src/router/chat.py                                  │   │
│  │  - 解析请求 (ChatRequest)                           │   │
│  │  - 非流式 → llm_service.chat()                      │   │
│  │  - 流式 → StreamingResponse + async generator        │   │
│  └─────────────────────────────────────────────────────┘   │
│    │                                                       │
│    ▼                                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ src/service/llm.py                                  │   │
│  │  - OpenAI 客户端                                     │   │
│  │  - 非流式: client.chat.completions.create()         │   │
│  │  - 流式: stream=True + async for chunk              │   │
│  └─────────────────────────────────────────────────────┘   │
│    │                                                       │
│    │ 调用白山智算 API                                     │
│    ▼                                                       │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ https://api.edgefn.net/v1                           │   │
│  │ (白山智算 OpenAI 兼容 API)                          │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 目录结构

```
fish-Rag/
├── src/                          # 源代码
│   ├── main.py                   # 应用入口
│   ├── config.py                 # 配置管理
│   ├── router/                   # 路由层
│   │   └── chat.py              # 对话相关路由
│   ├── schema/                   # 数据模型层
│   │   └── chat.py              # Pydantic 模型
│   ├── service/                  # 业务逻辑层
│   │   └── llm.py               # LLM 调用封装
│   └── model/                    # 数据层
│       └── conversation.py        # 对话状态管理
├── tests/                         # 测试
├── docs/                          # 文档
│   ├── Python-Basics-For-JS-Developers.md
│   └── Code-Structure-Analysis.md
├── .env                          # 环境变量
└── pyproject.toml                # 项目配置
```

---

## 各模块详解

### 1. `src/config.py` - 配置管理

**职责：** 统一管理配置，敏感信息放 `.env`

```python
import os
from dotenv import load_dotenv

load_dotenv()  # 加载 .env 文件

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "默认值")
OPENAI_API_BASE = os.getenv("OPENAI_API_BASE", "https://api.edgefn.net/v1")
```

**好处：**
- API Key 不写在代码里
- 不同环境（开发/生产）用不同 `.env`
- 方便切换 API

---

### 2. `src/schema/chat.py` - 数据模型

**职责：** 定义请求/响应的数据结构，用 Pydantic 做验证

```python
from pydantic import BaseModel, Field
from typing import List

class Message(BaseModel):
    """单条消息"""
    role: str = Field(..., description="角色: user/assistant/system")
    content: str = Field(..., description="消息内容")

class ChatRequest(BaseModel):
    """对话请求"""
    messages: List[Message] = Field(..., description="对话历史")
    model: str = Field(default="DeepSeek-R1-0528-Qwen3-8B")
    temperature: float = Field(default=0.7, ge=0, le=2)
    stream: bool = Field(default=False)
```

**好处（类比前端 Zod/Valibot）：**
- 自动验证类型
- 自动转换（如 string → float）
- 自动生成文档
- 自动生成 OpenAPI schema

---

### 3. `src/service/llm.py` - LLM 服务

**职责：** 封装 LLM API 调用

```python
from openai import AsyncOpenAI

class LLMService:
    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_API_BASE,
        )

    async def chat(self, messages, model, temperature):
        """非流式对话"""
        response = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=temperature,
            stream=False,
        )
        return {
            "content": response.choices[0].message.content,
            "usage": { ... }
        }

    async def stream_chat(self, messages, model, temperature):
        """流式对话 - 返回 async generator"""
        stream = await self.client.chat.completions.create(
            model=model,
            messages=messages,
            stream=True,
        )
        async for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta  # 逐块返回
```

**设计模式：**
- 单例模式（`llm_service = LLMService()`）
- 封装 API 调用细节
- 统一错误处理

---

### 4. `src/model/conversation.py` - 对话管理

**职责：** 管理对话上下文/会话状态

```python
class Conversation:
    """单个对话会话"""
    def __init__(self, session_id=None):
        self.session_id = session_id
        self.messages = []
        self.created_at = datetime.now()

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})

    def get_context(self, max_turns=10):
        """获取最近 N 轮对话"""
        return self.messages[-max_turns * 2:]

class ConversationManager:
    """会话管理器"""
    def __init__(self):
        self.sessions: dict[str, Conversation] = {}

    def create_session(self) -> str:
        ...

    def get_session(self, session_id) -> Conversation:
        ...

    def delete_session(self, session_id):
        ...
```

**存储选择：**
- 当前：内存 dict（重启丢失）
- 生产：Redis（持久化 + 共享）

---

### 5. `src/router/chat.py` - 路由

**职责：** 定义 API 端点，分发请求

```python
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
import json

router = APIRouter(prefix="/chat", tags=["对话"])

@router.post("/")  # POST /chat/
async def chat(request: ChatRequest):
    """非流式对话"""
    response = await llm_service.chat(
        messages=request.messages,
        model=request.model,
        temperature=request.temperature,
    )
    return ChatResponse(...)

@router.post("/stream")
async def chat_stream(request: ChatRequest):
    """流式对话"""
    async def event_generator():
        async for chunk in llm_service.stream_chat(...):
            yield f"data: {json.dumps({'content': chunk})}\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
    )
```

**路由对照：**
| 方法 | 路径 | 功能 |
|------|------|------|
| POST | `/chat/` | 非流式对话 |
| POST | `/chat/stream` | 流式对话 |
| POST | `/chat/session` | 创建会话 |
| POST | `/chat/session/{id}` | 带上下文的对话 |
| DELETE | `/chat/session/{id}` | 删除会话 |

---

### 6. `src/main.py` - 应用入口

**职责：** 初始化 FastAPI 应用，配置中间件，注册路由

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.router import chat

app = FastAPI(title="Fish-RAG", version="0.1.0")

# CORS 中间件（允许跨域）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(chat.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

---

## API 测试

### 健康检查
```bash
curl http://localhost:8000/health
```

### 非流式对话
```bash
curl -X POST http://localhost:8000/chat/ \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"你好"}]}'
```

### 流式对话
```bash
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"讲个笑话"}]}'
```

### 带会话的对话
```bash
# 1. 创建会话
SESSION_ID=$(curl -s -X POST http://localhost:8000/chat/session | jq -r '.session_id')

# 2. 对话
curl -X POST "http://localhost:8000/chat/session/${SESSION_ID}" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"我叫张三"}]}'

# 3. 继续对话（上下文保持）
curl -X POST "http://localhost:8000/chat/session/${SESSION_ID}" \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"我叫什么？"}]}'
```

---

## 扩展方向

### 阶段1 完成后可添加：

1. **流式 SSE 完善**
   - 添加 `X-Accel-Buffering: no` header
   - 处理重连

2. **会话持久化**
   - 用 Redis 替代内存存储
   - 添加会话过期

3. **错误处理**
   - LLM 调用失败重试
   - 详细的错误日志

4. **测试**
   - pytest 单元测试
   - API 集成测试

### 后续阶段：

| 阶段 | 添加内容 |
|------|----------|
| 2 | 向量数据库集成 |
| 3 | RAG 检索增强 |
| 4 | LangGraph 智能体 |
| 5 | 前端界面 |
