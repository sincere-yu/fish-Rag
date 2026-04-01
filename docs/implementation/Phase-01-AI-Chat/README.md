# Phase 1：FastAPI 基础 + 聊天接口

**目标：** 从零搭建一个带流式输出的 AI 对话系统，前后端完整交互
**预计时间：** 2-3 天
**参考项目：** 语析 (Yuxi)
**代码位置：** `D:\study\shizhan\fish-Rag`

---

## 概述

### 整体架构

```
┌──────────────────────────────────────────────────────────────┐
│                        用户界面 (Vue)                         │
│   侧边栏：会话列表   │   主聊天区：消息流    │  工具栏：模式切换  │
└──────────────────────────────────────────────────────────────┘
                              ↕  HTTP (SSE)
┌──────────────────────────────────────────────────────────────┐
│                     FastAPI 后端 (:8000)                      │
│  ┌─────────┐  ┌──────────┐  ┌───────────┐  ┌─────────────┐   │
│  │ 路由层   │→ │ Schema   │→ │ LLM 服务  │→ │ 白山智算 API │   │
│  │ /chat   │  │ Pydantic │  │ OpenAI SDK│  │ (LLM 调用)  │   │
│  └─────────┘  └──────────┘  └───────────┘  └─────────────┘   │
│                ┌──────────────────┐                          │
│                │ 会话管理 (内存)    │                          │
│                └──────────────────┘                          │
└──────────────────────────────────────────────────────────────┘
```

### 两种对话模式

| 模式 | 行为 | API 端点 | 上下文 |
|------|------|---------|--------|
| **普通模式** | 每个请求独立，无记忆 | `/chat/stream` | ❌ 不带 |
| **会话模式** | 后端维护上下文，可连续对话 | `/chat/session/{id}/stream` | ✅ 自动追加 |

### 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 1.1 | 项目初始化 | ✅ | tasks/1.1-init.md |
| 1.2 | 需求分析与技术选型 | ✅ | tasks/1.2-requirements.md |
| 1.3 | config.py 配置管理 | ✅ | tasks/1.3-config.md |
| 1.4 | schema/chat.py | ✅ | tasks/1.4-schema.md |
| 1.5 | service/llm.py | ✅ | tasks/1.5-llm-service.md |
| 1.6 | model/conversation.py | ✅ | tasks/1.6-conversation.md |
| 1.7 | router/chat.py (8个端点) | ✅ | tasks/1.7-chat-router.md |
| 1.8 | main.py | ✅ | tasks/1.8-main.md |
| 1.9 | 前端 api/chat.js | ✅ | tasks/1.9-frontend-api.md |
| 1.10 | 前端 ChatRoom.vue | ✅ | tasks/1.10-chatroom.md |
| 1.11 | Vite 代理配置 | ✅ | tasks/1.11-vite-proxy.md |
| — | 启动脚本 (start.bat) | ✅ | fish-Rag/start.bat |
| — | 验收测试 | ✅ | verification.md |

---

## 文件结构

```
Phase-01-AI-Chat/
├── README.md           # 本文件：概述 + 任务清单
├── tasks/             # 各功能点详细实现
│   ├── 1.1-init.md
│   ├── 1.2-requirements.md
│   ├── 1.3-config.md
│   ├── 1.4-schema.md
│   ├── 1.5-llm-service.md
│   ├── 1.6-conversation.md
│   ├── 1.7-chat-router.md
│   ├── 1.8-main.md
│   ├── 1.9-frontend-api.md
│   ├── 1.10-chatroom.md
│   └── 1.11-vite-proxy.md
└── verification.md     # 验收标准 + curl 命令
```

---

## 遇到的问题

| 日期 | 问题 | 解决 |
|------|------|------|
| 2026-03 | fetch 未 await 导致 stream 不工作 | `async function` + `await fetch()` |
| 2026-03 | assistantMsg 用普通对象，流式不实时 | 改用 `reactive()` 创建消息对象 |
| 2026-03 | 多进程占端口 8000 导致 404 | `taskkill /f /im python.exe` |
| 2026-03 | reactive([]) 数组不追踪内部对象属性变化 | 放入数组的对象必须本身是 reactive |

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| FastAPI StreamingResponse | SSE 流式响应 |
| SSE 格式 | `data: {"content": "x"}\n\n` |
| Pydantic 数据验证 | 类似 JS 的 Zod |
| Vue 3 reactive | 响应式对象 |
| SSE callback 模式 | 实时流式渲染（优于 async generator） |
| TextDecoder stream: true | 处理 UTF-8 截断 |

---

## 下一步

→ [Phase 2：RAG 核心 - 文档解析 + Embedding 向量化](../Phase-02-RAG-Document-Embedding.md)
