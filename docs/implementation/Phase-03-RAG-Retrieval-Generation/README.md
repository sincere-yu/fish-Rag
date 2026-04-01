# Phase 3：RAG 核心 - 向量检索 + 生成

**目标：** 实现查询 → 检索 → 生成完整 RAG 流程
**预计时间：** 1-2 天
**前置知识：** Phase 2 完成
**代码位置：** `D:\study\shizhan\fish-Rag`

---

## 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 3.1 | RAG 查询路由（检索+生成） | ✅ | tasks/3.1-rag-router.md |
| 3.2 | Prompt 模板设计 | ✅ | tasks/3.2-prompt-template.md |
| 3.3 | 流式 RAG 响应 | ✅ | tasks/3.3-streaming-rag.md |

---

## 完整 RAG 流程

```
用户查询
    ↓
┌─────────────────┐
│  检索           │  query → embedding → Chroma 相似度搜索
│  retrieval.py  │  → Top-K 相关文档块
└────────┬────────┘
         ↓
┌─────────────────┐
│  Prompt 拼接    │  系统提示 + 检索内容 + 用户问题
│  prompt.py     │
└────────┬────────┘
         ↓
┌─────────────────┐
│  LLM 生成       │  调用 Phase 1 的 LLM 服务
│  llm.py         │
└─────────────────┘
```

---

## 项目结构（新增）

```
backend/src/
├── service/
│   └── rag/
│       └── retrieval.py   # 检索 + Prompt 拼接
└── router/
    └── rag.py             # /rag/chat 流式问答路由
```

---

## 遇到的问题

| 日期 | 问题 | 解决 |
|------|------|------|
| 2026-03-31 | `llm.stream_chat` 期望 `Message` 对象，传 dict 报错 | 改用 `Message(role=..., content=...)` |

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| RAG | Retrieval-Augmented Generation，检索增强生成 |
| Top-K 检索 | 取相似度最高的 K 个文档块 |
| Prompt 模板 | 将检索结果拼接进提示词 |
| 流式生成 | SSE 实时推送 LLM 输出 |

---

## 下一步

→ [Phase 4：前端增强 - 知识库问答 UI](../Phase-04-Frontend-Enhanced-UI/README.md)
