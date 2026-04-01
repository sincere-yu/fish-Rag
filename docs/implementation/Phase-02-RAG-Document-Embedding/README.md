# Phase 2：RAG 核心 - 文档解析 + Embedding 向量化

**目标：** 实现文档上传 → 解析 → 分块 → 向量化 → 存储进向量数据库
**预计时间：** 2-3 天
**前置知识：** Phase 1 完成
**代码位置：** `D:\study\shizhan\fish-Rag`

---

## 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 2.1 | 安装 RAG 依赖 (chromadb/pymupdf/python-docx) | ✅ | tasks/2.1-dependencies.md |
| 2.2 | 创建 RAG 服务目录结构 | ✅ | tasks/2.2-structure.md |
| 2.3 | 实现 DocumentParser（PDF/DOCX/TXT/MD） | ✅ | tasks/2.3-parser.md |
| 2.4 | 实现 TextChunker（固定长度分块） | ✅ | tasks/2.4-chunker.md |
| 2.5 | 实现 Embedder（Embedding API） | ✅ | tasks/2.5-embedder.md |
| 2.6 | 实现 VectorStore（Chroma 向量库） | ✅ | tasks/2.6-vectorstore.md |
| 2.7 | 实现文档上传/检索/删除路由 | ✅ | tasks/2.7-document-router.md |

---

## 完整流程

```
文档上传
    ↓
┌─────────────────┐
│  文档解析        │  PDF/Word/MD/TXT → 纯文本
│  parser.py      │
└────────┬────────┘
         ↓
┌─────────────────┐
│  文本分块        │  长文本 → 小的 chunk（500字/块）
│  chunker.py     │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Embedding 向量  │  文本 → 浮点数向量 [0.1, -0.3, ...]
│  embedder.py    │
└────────┬────────┘
         ↓
┌─────────────────┐
│  向量数据库存储   │  Chroma
│  vector_store.py│
└─────────────────┘
```

---

## 项目结构（新增）

```
backend/src/
├── service/
│   └── rag/
│       ├── __init__.py
│       ├── parser.py       # PDF/DOCX/TXT/MD 解析
│       ├── chunker.py       # 固定长度分块（500字/块，50字重叠）
│       ├── embedder.py      # BGE/Ollama 两种 Embedding 支持
│       └── vector_store.py  # Chroma 向量数据库封装
└── router/
    └── document.py          # /documents/upload, /search, /{id}
```

---

## 遇到的问题

| 日期 | 问题 | 解决 |
|------|------|------|
| 2026-03-31 | python-multipart 未安装，文件上传报错 | `uv add python-multipart` |
| 2026-03-31 | BGE Docker 不可用（Docker Desktop 未运行） | 改用 Ollama nomic-embed-text（768维），配置 EMBEDDER_TYPE=ollama |
| 2026-03-31 | 上传时 BGE API 返回 502 | 重启后端使配置生效 |

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| Parser | 解析 PDF/DOCX/TXT/MD 为纯文本 |
| Chunking | 将长文本切分成小块的策略 |
| Embedding | 文本→向量的过程 |
| Vector Store | 存储和检索向量 |
| Chroma | 轻量级向量数据库 |

---

## 下一步

→ [Phase 3：RAG 核心 - 向量检索 + 生成](../Phase-03-RAG-Retrieval-Generation/README.md)
