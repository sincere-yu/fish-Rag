# Fish-RAG 项目文档

> 本项目是从零复现语析 (Yuxi) 知识库智能体平台的实战学习项目。

---

## 当前完成进度

| 阶段 | 内容 | 状态 | 代码位置 |
|------|------|------|---------|
| **Phase 1** | FastAPI 基础 + 聊天接口 | ✅ **已完成** | `fish-Rag/backend/` + `fish-Rag/web/` |
| Phase 2 | RAG 核心 - 文档解析 + Embedding | 📋 文档已写 | 待实现 |
| Phase 3 | RAG 核心 - 向量检索 + 生成 | 📋 文档已写 | 待实现 |
| Phase 4 | 前端 - Vue 聊天界面完善 | 📋 文档已写 | 待实现 |
| Phase 5 | 知识图谱集成 (LightRAG) | 📋 文档已写 | 待实现 |
| Phase 6 | LangGraph 智能体架构 | 📋 文档已写 | 待实现 |
| Phase 7 | 企业级功能 (Auth/RBAC) | 📋 文档已写 | 待实现 |
| Phase 8 | 部署与优化 (Docker) | 📋 文档已写 | 待实现 |

**✅ = 代码已完成**
**📋 = 文档已写，待实战实现**

---

## Phase 1 已完成功能

### 后端 API (`localhost:8000`)

| 接口 | 方法 | 功能 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/chat/` | POST | 非流式对话 |
| `/chat/stream` | POST | 流式对话 (SSE) |
| `/chat/session` | POST | 创建会话 |
| `/chat/sessions` | GET | 列出所有会话 |
| `/chat/session/{id}` | GET | 获取会话历史 |
| `/chat/session/{id}` | POST | 会话上下文对话（带历史） |
| `/chat/session/{id}/stream` | POST | 会话上下文流式对话 |
| `/chat/session/{id}` | DELETE | 删除会话 |

### 前端 (`localhost:5173`)

| 功能 | 状态 |
|------|------|
| 会话列表（侧边栏） | ✅ |
| 新建/切换/删除会话 | ✅ |
| 流式输出（打字机效果） | ✅ |
| 普通/流式模式切换 | ✅ |
| 会话/普通模式切换 | ✅ |
| 启动时同步后端会话列表 | ✅ |
| 响应式消息展示 | ✅ |

---

## 如何运行 Phase 1

### 一键启动

```bash
# 在 fish-Rag 目录下
双击 start.bat
```

### 手动启动

```bash
# 后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000

# 前端（新终端）
cd D:\study\shizhan\fish-Rag\web
npm install   # 首次运行需要
npm run dev
```

### 验收测试

```bash
# 健康检查
curl http://localhost:8000/health

# 非流式对话
curl -X POST http://localhost:8000/chat/ \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"\u4f60\u597d"}]}'

# 创建会话
curl -X POST http://localhost:8000/chat/session

# 列出所有会话
curl http://localhost:8000/chat/sessions
```

### 打开浏览器

访问 http://localhost:5173

---

## 项目结构

```
fish-Rag/
├── backend/                   # FastAPI 后端
│   └── src/
│       ├── main.py           # 应用入口
│       ├── config.py         # 配置管理
│       ├── router/chat.py   # 对话路由
│       ├── schema/chat.py   # Pydantic 数据模型
│       ├── service/llm.py   # LLM 服务封装
│       └── model/conversation.py  # 会话管理
├── web/                       # Vue 前端
│   └── src/
│       ├── api/chat.js       # API 封装 + SSE 处理
│       ├── components/ChatRoom.vue  # 聊天主组件
│       └── main.js
├── docs/                      # 学习文档
│   ├── 01-Python-Basics-For-JS-Developers.md  # Python 速查
│   └── 02-Code-Structure-Analysis.md          # 代码结构解析
├── start.bat                  # 一键启动脚本
└── stop.bat                   # 停止脚本
```

---

## Phase 1 核心知识点

### 后端
- **FastAPI** 路由、依赖注入、Pydantic 数据验证
- **StreamingResponse** SSE 流式响应原理
- **async/await** 异步编程
- **ConversationManager** 会话状态管理

### 前端
- **Vue 3 Composition API** ref / reactive / computed / onMounted
- **SSE 流式处理** callback 模式（非 async generator）
- **TextDecoder + Buffer** 处理 UTF-8 截断
- **reactive 对象** vs 普通对象放入 reactive 数组的区别

### 两种对话模式

| 模式 | 效果 | API |
|------|------|-----|
| 普通 | 每个请求独立，无记忆 | `/chat/stream` |
| 会话 | 后端维护上下文，连续对话 | `/chat/session/{id}/stream` |

---

## 下一步

→ [Phase 2：RAG 核心 - 文档解析 + Embedding 向量化](../docs/implementation/Phase-02-RAG-Document-Embedding.md)

继续实战：从零实现文档上传 → 分块 → 向量化 → 存入向量数据库
