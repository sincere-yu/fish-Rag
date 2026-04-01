# Phase 5：知识图谱

**目标：** 将文档内容抽取为知识图谱，实现基于图谱的问答
**预计时间：** 2-3 天
**前置知识：** Phase 3 + Phase 4 完成
**代码位置：** `D:\study\shizhan\fish-Rag`

---

## 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 5.1 | Neo4j 图数据库安装 | ⬜ | tasks/5.1-neo4j-setup.md |
| 5.2 | 实体抽取服务 | ⬜ | tasks/5.2-entity-extraction.md |
| 5.3 | 关系抽取服务 | ⬜ | tasks/5.3-relation-extraction.md |
| 5.4 | 图谱存储接口 | ⬜ | tasks/5.4-graph-storage.md |
| 5.5 | 图谱问答路由 | ⬜ | tasks/5.5-graph-qa.md |
| 5.6 | 验收 | ⬜ | verification.md |

---

## 知识图谱流程

```
文档文本
    ↓
┌─────────────────┐
│  NLP 实体抽取   │  人名、地名、机构名、概念
│  LLM/NER        │
└────────┬────────┘
         ↓
┌─────────────────┐
│  关系抽取        │  CEO_of, 位于, 属于
│  LLM Relation   │
└────────┬────────┘
         ↓
┌─────────────────┐
│  Neo4j 存储     │  (节点) -[关系]-> (节点)
│  图数据库       │
└────────┬────────┘
         ↓
┌─────────────────┐
│  图谱问答        │  CQL 查询 + LLM 生成
│  Graph QA       │
└─────────────────┘
```

---

## 项目结构（新增）

```
backend/src/
├── service/
│   └── kg/
│       ├── extractor.py    # 5.2-5.3 实体/关系抽取
│       ├── graph_store.py  # 5.4 Neo4j 存储
│       └── graph_qa.py     # 5.5 图谱问答
└── router/
    └── kg.py               # 5.5 路由
```

---

## 遇到的问题

| 日期 | 问题 | 解决 |
|------|------|------|

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| NER | Named Entity Recognition，命名实体识别 |
| 关系抽取 | 从文本中抽取实体间关系 |
| Neo4j | 主流图数据库，CQL 查询语言 |
| Cypher | Neo4j 的 SQL 类查询语言 |
| Graph QA | 基于知识图谱的问答 |

---

## 下一步

→ [Phase 6：LangGraph Agent](../Phase-06-LangGraph-Agent/README.md)
