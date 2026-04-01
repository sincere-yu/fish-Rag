# Fish-RAG

最简 AI 对话 + RAG 系统，用于学习 FastAPI、RAG、LangGraph 等技术。

## 项目结构

```
fish-Rag/
├── backend/              # 后端（FastAPI）
│   ├── src/
│   │   ├── main.py       # 应用入口
│   │   ├── config.py     # 配置
│   │   ├── router/       # 路由
│   │   ├── schema/       # 数据模型
│   │   ├── service/      # 业务逻辑
│   │   └── model/        # 数据模型
│   ├── tests/
│   ├── pyproject.toml
│   └── .env
├── web/                 # 前端（Vue 3）
├── docs/                # 学习文档
└── .venv/               # Python 虚拟环境
```

## 快速启动

### 1. 启动后端

```bash
cd backend
uv sync
uv run uvicorn src.main:app --reload --port 8000
```

### 2. 启动前端

```bash
cd web
npm install
npm run dev
```

访问 http://localhost:5173

## 已完成功能

- [x] FastAPI 基础对话 API
- [x] 流式响应（SSE）
- [x] 对话上下文管理
- [x] 会话管理

## 学习文档

- [docs/01-Python-Basics-For-JS-Developers.md](docs/01-Python-Basics-For-JS-Developers.md) - Python 基础（JS 开发者）
- [docs/02-Code-Structure-Analysis.md](docs/02-Code-Structure-Analysis.md) - 代码结构解析

## API 接口

| 接口 | 方法 | 功能 |
|------|------|------|
| `/health` | GET | 健康检查 |
| `/chat/` | POST | 普通对话 |
| `/chat/stream` | POST | 流式对话 |
| `/chat/session` | POST | 创建会话 |
| `/chat/session/{id}` | POST | 带上下文对话 |
| `/chat/session/{id}` | DELETE | 删除会话 |

## 后续计划

| 阶段 | 内容 |
|------|------|
| 阶段2 | 向量数据库 + RAG |
| 阶段3 | RAG 优化 |
| 阶段4 | LangGraph 智能体 |
| 阶段5 | 前端界面完善 |
