# 语析 (Yuxi) 复现实战 - 学习路线图

> 从零构建企业级 RAG + 知识图谱智能体平台

---

## 当前进度总览

| 阶段 | 内容 | 状态 | 代码位置 |
|------|------|------|---------|
| **Phase 1** | FastAPI 基础 + 聊天接口 | ✅ 已完成 | `fish-Rag/backend/` + `fish-Rag/web/` |
| Phase 2 | RAG 核心 - 文档解析 + Embedding | 📋 文档就绪 | 待实现 |
| Phase 3 | RAG 核心 - 向量检索 + 生成 | 📋 文档就绪 | 待实现 |
| Phase 4 | 前端 - Vue 聊天界面完善 | 📋 文档就绪 | 待实现 |
| Phase 5 | 知识图谱集成 (LightRAG) | 📋 文档就绪 | 待实现 |
| Phase 6 | LangGraph 智能体架构 | 📋 文档就绪 | 待实现 |
| Phase 7 | 企业级功能 (Auth/RBAC) | 📋 文档就绪 | 待实现 |
| Phase 8 | 部署与优化 (Docker) | 📋 文档就绪 | 待实现 |

**✅ = 代码已完成并验收通过**
**📋 = 文档已写，待实战实现**

---

## 核心技术栈

| 层级 | 技术 |
|------|------|
| 后端框架 | FastAPI + Uvicorn |
| LLM | OpenAI 兼容 API (白山智算) |
| 向量数据库 | Chroma (学习用) |
| 图谱 | LightRAG |
| 智能体 | LangGraph |
| 前端 | Vue 3 + Vite |
| 部署 | Docker Compose |

---

## 各阶段任务清单（简版）

### Phase 1：FastAPI 基础 + 聊天接口 ✅

| # | 任务 | 状态 |
|---|------|------|
| 1.1 | 安装依赖 | ✅ |
| 1.2 | 目录结构 | ✅ |
| 1.3 | config.py | ✅ |
| 1.4 | schema/chat.py | ✅ |
| 1.5 | service/llm.py | ✅ |
| 1.6 | model/conversation.py | ✅ |
| 1.7 | router/chat.py (8个端点) | ✅ |
| 1.8 | main.py | ✅ |
| 1.9 | 前端 api/chat.js | ✅ |
| 1.10 | 前端 ChatRoom.vue | ✅ |
| 1.11 | Vite 代理配置 | ✅ |
| 1.12 | start.bat / stop.bat | ✅ |
| 1.13 | 验收测试全部通过 | ✅ |

### Phase 2：RAG 核心 - 文档解析 + Embedding

| # | 任务 | 状态 |
|---|------|------|
| 2.1 | 安装 RAG 依赖 | ⬜ |
| 2.2 | RAG 服务目录结构 | ⬜ |
| 2.3 | DocumentParser | ⬜ |
| 2.4 | TextChunker | ⬜ |
| 2.5 | Embedder | ⬜ |
| 2.6 | VectorStore (Chroma) | ⬜ |
| 2.7 | POST /documents/ | ⬜ |
| 2.8 | POST /documents/search | ⬜ |
| 2.9 | DELETE /documents/{id} | ⬜ |
| 2.10 | 注册路由到 main.py | ⬜ |

### Phase 3：RAG 核心 - 向量检索 + 生成

| # | 任务 | 状态 |
|---|------|------|
| 3.1 | RAGService.retrieve() | ⬜ |
| 3.2 | Prompt 组装 | ⬜ |
| 3.3 | RAGService.generate() | ⬜ |
| 3.4 | POST /chat/rag | ⬜ |
| 3.5 | Query 改写（可选） | ⬜ |
| 3.6 | Reranker（可选） | ⬜ |

### Phase 4：前端 - Vue 聊天界面完善

| # | 任务 | 状态 |
|---|------|------|
| 4.1 | DocumentUpload.vue | ⬜ |
| 4.2 | SourceDocs.vue | ⬜ |
| 4.3 | document.js API | ⬜ |
| 4.4 | ChatRoom RAG 模式 | ⬜ |
| 4.5 | source_docs 显示 | ⬜ |
| 4.6 | Pinia 状态管理（可选） | ⬜ |

### Phase 5：知识图谱集成

| # | 任务 | 状态 |
|---|------|------|
| 5.1 | 安装 LightRAG | ⬜ |
| 5.2 | kg_service 目录 | ⬜ |
| 5.3 | LightRAG 初始化 | ⬜ |
| 5.4 | insert_text() | ⬜ |
| 5.5 | query() | ⬜ |
| 5.6 | /kg/* 路由 | ⬜ |
| 5.7 | 混合检索 | ⬜ |

### Phase 6：LangGraph 智能体架构

| # | 任务 | 状态 |
|---|------|------|
| 6.1 | 安装 LangGraph | ⬜ |
| 6.2 | AgentState 定义 | ⬜ |
| 6.3 | LLM Router 节点 | ⬜ |
| 6.4 | Answer / Tool 节点 | ⬜ |
| 6.5 | StateGraph 构建 | ⬜ |
| 6.6 | POST /agent/chat | ⬜ |
| 6.7 | 工具定义 | ⬜ |

### Phase 7：企业级功能

| # | 任务 | 状态 |
|---|------|------|
| 7.1 | JWT 认证 | ⬜ |
| 7.2 | RBAC 权限 | ⬜ |
| 7.3 | 文件存储 S3 | ⬜ |
| 7.4 | 审计日志 | ⬜ |
| 7.5 | MCP 集成（可选） | ⬜ |
| 7.6 | 速率限制（可选） | ⬜ |

### Phase 8：部署与优化

| # | 任务 | 状态 |
|---|------|------|
| 8.1 | backend/Dockerfile | ⬜ |
| 8.2 | web/Dockerfile + nginx | ⬜ |
| 8.3 | docker-compose.yml | ⬜ |
| 8.4 | Redis 会话存储 | ⬜ |
| 8.5 | 健康检查 | ⬜ |
| 8.6 | CI/CD | ⬜ |
| 8.7 | .env.production | ⬜ |
| 8.8 | docker compose up -d | ⬜ |

---

## 项目结构

```
D:\study\shizhan\
├── docs/
│   ├── learning-path/               # 学习路线图（概念性）
│   └── implementation/              # ✅ 实战实现文档
│       ├── README.md               # 本文件
│       ├── Phase-01-AI-Chat/      # ✅ Phase 1 详细文档
│       ├── Phase-02-RAG-Document-Embedding.md  # 📋 Phase 2 文档
│       ├── Phase-03-RAG-Retrieval-Generation.md # 📋 Phase 3 文档
│       ├── Phase-04-Frontend-Enhanced-UI.md    # 📋 Phase 4 文档
│       ├── Phase-05-Knowledge-Graph.md         # 📋 Phase 5 文档
│       ├── Phase-06-LangGraph-Agent.md         # 📋 Phase 6 文档
│       ├── Phase-07-Enterprise-Features.md      # 📋 Phase 7 文档
│       └── Phase-08-Deployment.md              # 📋 Phase 8 文档
│
├── fish-Rag/                        # ✅ Phase 1 成果
│   ├── backend/
│   │   └── src/
│   │       ├── main.py             # ✅
│   │       ├── config.py          # ✅
│   │       ├── router/chat.py     # ✅ 8个端点
│   │       ├── schema/chat.py     # ✅
│   │       ├── service/llm.py     # ✅
│   │       └── model/conversation.py  # ✅
│   ├── web/
│   │   ├── src/
│   │   │   ├── api/chat.js       # ✅
│   │   │   └── components/ChatRoom.vue  # ✅
│   │   ├── vite.config.js        # ✅
│   │   └── package.json          # ✅
│   └── docs/                     # ✅ Phase 1 学习文档
│       ├── README.md
│       ├── 01-Python-Basics-For-JS-Developers.md
│       └── 02-Code-Structure-Analysis.md
│
└── Yuxi-main/                      # 原项目（参考）
```

---

## 如何开始

### Phase 1 已完成，直接运行

```bash
# 启动后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000

# 启动前端
cd D:\study\shizhan\fish-Rag\web
npm run dev

# 访问 http://localhost:5173
```

### 继续 Phase 2

1. 阅读 `docs/implementation/Phase-02-RAG-Document-Embedding.md`
2. 按任务清单逐项实现
3. 每完成一项打 ✅
4. 遇到问题记录到文档末尾表格

---

## 进度记录

| 日期 | 阶段 | 完成内容 | 遇到的问题 |
|------|------|---------|-----------|
| 2026-03-30 | Phase 1 | Docker 环境、项目初始化 | Docker 代理继承 127.0.0.1:7890 |
| 2026-03-31 | Phase 1 | 后端 API 全部完成 | fetch 未 await；reactive bug |
| 2026-03-31 | Phase 1 | 前后端打通，文档对齐 | 后端多进程占端口 8000 |
| 2026-03-31 | Phase 2-8 | 文档全部补全 | - |

---

## 参考资源

- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [LangGraph 文档](https://langchain-ai.github.io/langgraph/)
- [Chroma 向量数据库](https://docs.trychroma.com/)
- [BGE Embedding 模型](https://github.com/flagbrew/pkuseg-python)
- [LightRAG](https://github.com/HKUDS/LightRAG)
- [Yuxi 原项目](../Yuxi-main/)
