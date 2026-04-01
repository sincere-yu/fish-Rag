# 语析 (Yuxi) 项目架构分析

> 本文档对语析项目进行技术架构分析，为仿写提供参考

## 1. 技术栈总览

### 前端技术栈
| 技术 | 版本 | 用途 |
|------|------|------|
| Vue 3 | 3.4+ | 核心框架 |
| Vite | 5.x | 构建工具 |
| TypeScript | 5.x | 类型系统 |
| Pinia | 2.x | 状态管理 |
| Vue Router | 4.x | 路由管理 |
| Ant Design Vue | 4.x | UI 组件库 |
| AntV G6 | 4.x | 图谱可视化 |
| Tiptap | 2.x | 富文本编辑器 |

### 后端技术栈
| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.12+ | 核心语言 |
| FastAPI | 0.115+ | Web 框架 |
| SQLAlchemy | 2.x | ORM |
| LangGraph | 0.2+ | 智能体编排 |
| LightRAG | 0.1+ | 知识图谱 |
| Pydantic | 2.x | 数据验证 |
| asyncpg | 0.30+ | PostgreSQL 异步驱动 |
| Redis | 7.x | 缓存/消息队列 |

### 基础设施
| 技术 | 用途 |
|------|------|
| Docker Compose | 容器编排 |
| PostgreSQL | 主数据库 |
| Redis | 缓存/会话 |
| MinIO | S3 兼容对象存储 |
| Qdrant/Milvus | 向量数据库（可选） |

---

## 2. 前端架构分析

### 2.1 项目结构

```
web/src/
├── apis/                    # API 层
│   ├── index.ts            # API 实例
│   ├── chat.ts             # 聊天相关 API
│   ├── knowledge.ts        # 知识库 API
│   └── agent.ts            # 智能体 API
│
├── components/             # 通用组件
│   ├── chat/               # 聊天组件
│   │   ├── ChatMessage.vue
│   │   ├── ChatInput.vue
│   │   └── ChatContainer.vue
│   ├── graph/              # 图谱组件
│   │   └── GraphView.vue
│   └── common/             # 通用组件
│       ├── FileUpload.vue
│       └── Loading.vue
│
├── views/                  # 页面
│   ├── HomeView.vue
│   ├── ChatView.vue
│   ├── KnowledgeBaseView.vue
│   ├── AgentConfigView.vue
│   └── SettingsView.vue
│
├── stores/                 # Pinia 状态
│   ├── chatStore.ts
│   ├── knowledgeStore.ts
│   └── userStore.ts
│
├── composables/             # 组合式函数
│   ├── useStreamSmoother.ts  # 流式响应平滑
│   ├── useFileUpload.ts
│   └── usePagination.ts
│
├── router/                  # 路由配置
│   └── index.ts
│
└── assets/
    └── css/
        ├── base.css         # 全局样式变量
        └── theme.css         # 主题配置
```

### 2.2 核心模块

#### Chat 模块
- 消息列表展示
- 流式消息接收
- 消息类型区分（user/assistant/system）
- Markdown 渲染
- 代码高亮

#### Knowledge 模块
- 知识库列表
- 文档上传
- 分块预览
- 向量配置

#### Graph 模块
- 图谱可视化
- 节点交互
- 子图展开

### 2.3 API 调用模式

```typescript
// 统一 API 实例
const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 60000
})

// 拦截器处理
api.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      // 处理未授权
    }
    return Promise.reject(error)
  }
)

// 流式请求
export const streamChat = (message: string) => {
  return api.post('/chat/stream', { message }, {
    responseType: 'stream'
  })
}
```

---

## 3. 后端架构分析

### 3.1 项目结构

```
backend/package/yuxi/
├── main.py                  # FastAPI 应用入口
│
├── agents/                  # 智能体模块
│   ├── __init__.py
│   ├── graph/              # LangGraph 图定义
│   │   ├── compiler.py     # 图编译
│   │   └── state.py        # State 定义
│   ├── nodes/              # 图节点
│   │   ├── chat.py         # 聊天节点
│   │   ├── tools.py        # 工具节点
│   │   └── rag.py          # RAG 节点
│   └── base.py             # 智能体基类
│
├── knowledge/               # 知识库模块
│   ├── __init__.py
│   ├── parser/             # 文档解析
│   │   ├── base.py         # Parser 基类
│   │   ├── pdf.py          # PDF 解析
│   │   ├── docx.py         # Word 解析
│   │   └── markdown.py     # Markdown 解析
│   ├── chunk/              # 分块策略
│   │   ├── base.py
│   │   └── recursive.py   # 递归分块
│   ├── embedding/          # Embedding
│   │   └── base.py
│   └── retrieval/          # 检索
│       └── vector.py
│
├── services/               # 业务逻辑层
│   ├── chat_service.py    # 聊天服务
│   ├── rag_service.py     # RAG 服务
│   ├── knowledge_service.py # 知识库服务
│   └── graph_service.py    # 图谱服务
│
├── repositories/           # 数据访问层
│   ├── base.py            # 基础 Repository
│   ├── chat_repo.py
│   └── knowledge_repo.py
│
├── models/                 # 数据模型
│   ├── user.py
│   ├── chat.py
│   └── knowledge.py
│
├── plugins/                # 插件系统
│   ├── skills/             # Skills 插件
│   └── mcp/                # MCP 协议
│
├── storage/                # 文件存储
│   └── minio.py            # MinIO 客户端
│
├── config/                 # 配置管理
│   └── settings.py        # Pydantic Settings
│
└── utils/                  # 工具函数
    └── helpers.py
```

### 3.2 核心服务分析

#### Chat Service
```python
class ChatService:
    async def chat(self, message: str, thread_id: str):
        # 1. 获取对话历史
        history = await self.chat_repo.get_history(thread_id)

        # 2. 调用智能体处理
        response = await self.agent.graph.invoke({
            "messages": history + [message]
        })

        # 3. 保存对话
        await self.chat_repo.save_message(thread_id, message, response)

        return response

    async def stream_chat(self, message: str, thread_id: str):
        # 流式响应实现
        async for token in self.agent.graph.stream(message):
            yield token
```

#### RAG Service
```python
class RAGService:
    async def retrieve(self, query: str, top_k: int = 5):
        # 1. 查询向量化
        query_vector = await self.embedding.embed(query)

        # 2. 向量检索
        results = await self.vector_store.search(query_vector, top_k)

        # 3. Rerank（可选）
        if self.rerank_model:
            results = await self.rerank.rerank(query, results)

        return results

    async def add_document(self, file_path: str):
        # 1. 解析文档
        text = await self.parser.parse(file_path)

        # 2. 分块
        chunks = self.chunker.chunk(text)

        # 3. 向量化
        embeddings = await self.embedding.embed_batch(chunks)

        # 4. 存储
        await self.vector_store.add(chunks, embeddings)
```

### 3.3 数据库模型

```python
# 用户模型
class User(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    role: Mapped[str] = mapped_column(String, default="user")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())

# 对话模型
class Thread(Base):
    __tablename__ = "threads"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"))
    agent_id: Mapped[str] = mapped_column(String, nullable=True)
    title: Mapped[str] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())

# 消息模型
class Message(Base):
    __tablename__ = "messages"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    thread_id: Mapped[str] = mapped_column(String, ForeignKey("threads.id"))
    role: Mapped[str] = mapped_column(String)  # user/assistant/system
    content: Mapped[str] = mapped_column(Text)
    metadata: Mapped[dict] = mapped_column(JSON, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())

# 知识库模型
class KnowledgeBase(Base):
    __tablename__ = "knowledge_bases"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"))
    name: Mapped[str] = mapped_column(String)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    embedding_model: Mapped[str] = mapped_column(String)
    vector_store: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=func.now())
```

---

## 4. API 接口规范

### 4.1 认证接口
```
POST /api/auth/login     # 登录
POST /api/auth/register  # 注册
POST /api/auth/logout    # 登出
```

### 4.2 聊天接口
```
POST /api/chat              # 发送消息
POST /api/chat/stream       # 流式发送消息
GET  /api/chat/threads      # 获取对话列表
GET  /api/chat/threads/{id} # 获取单个对话
DELETE /api/chat/threads/{id} # 删除对话
```

### 4.3 知识库接口
```
GET    /api/knowledge              # 获取知识库列表
POST   /api/knowledge              # 创建知识库
GET    /api/knowledge/{id}        # 获取知识库详情
DELETE /api/knowledge/{id}        # 删除知识库
POST   /api/knowledge/{id}/upload  # 上传文档
GET    /api/knowledge/{id}/chunks # 获取文档块
```

### 4.4 智能体接口
```
GET    /api/agents                # 获取智能体列表
POST   /api/agents                # 创建智能体
GET    /api/agents/{id}          # 获取智能体配置
PUT    /api/agents/{id}          # 更新智能体配置
```

---

## 5. 仿写优先级建议

### 第一优先级（核心功能）
1. FastAPI 后端架子 + 聊天 API
2. 简单的 RAG 流程（文档 → 分块 → Embedding → 检索 → 生成）
3. Vue 前端聊天界面

### 第二优先级（完善功能）
4. 多格式文档解析
5. 流式响应优化
6. 用户对话历史

### 第三优先级（高级功能）
7. 知识图谱集成
8. LangGraph 智能体
9. 权限管理系统

### 第四优先级（企业功能）
10. 文件上传系统（MinIO）
11. MCP 插件支持
12. Skills 扩展系统
13. API Key 认证

---

## 6. 关键技术难点

| 难点 | 说明 | 学习建议 |
|------|------|----------|
| 流式响应 | SSE 实现、前端数据处理 | 先用 polling 代替 |
| 向量检索 | 选型 Qdrant/Chroma | 先用 Chroma 学概念 |
| LLM 调用 | API 封装、错误处理 | 先用 OpenAI SDK |
| 图谱可视化 | D3/G6 绑定复杂数据 | 先用现成组件 |
| LangGraph | 状态管理、节点设计 | 从简单线性图开始 |

---

## 7. 学习路径推荐

```
Week 1: 环境搭建 + FastAPI 基础
  ↓
Week 2: 实现简单 RAG 流程
  ↓
Week 3: Vue 前端聊天界面
  ↓
Week 4: 流式响应 + 对话历史
  ↓
Week 5: 文档解析完善
  ↓
Week 6: 知识图谱入门
  ↓
Week 7: LangGraph 智能体
  ↓
Week 8: Docker 部署 + 优化
```

---

*文档版本：v1.0*
*更新日期：2026-03-29*
*参考项目：https://github.com/xerrors/Yuxi*
