# Phase 6：LangGraph Agent

**目标：** 使用 LangGraph 构建多步骤 Agent，实现复杂推理和工具调用
**预计时间：** 2-3 天
**前置知识：** Phase 3 + Phase 5 完成
**代码位置：** `D:\study\shizhan\fish-Rag`

---

## 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 6.1 | LangGraph 安装 | ⬜ | tasks/6.1-langgraph-install.md |
| 6.2 | 定义 Agent 状态和节点 | ⬜ | tasks/6.2-agent-state.md |
| 6.3 | 定义工具（Tools） | ⬜ | tasks/6.3-tools.md |
| 6.4 | 构建图和路由 | ⬜ | tasks/6.4-graph-routing.md |
| 6.5 | Agent 对话路由 | ⬜ | tasks/6.5-agent-router.md |
| 6.6 | 验收 | ⬜ | verification.md |

---

## LangGraph 核心概念

```
Agent Graph（状态图）
    ├── State（状态）: messages, context, intermediate_steps
    ├── Node（节点）: 工具节点、LLM 节点
    ├── Edge（边）: 条件路由边、确定边
    └── Router（路由）: LLM 判断下一步走哪个节点
```

---

## 项目结构（新增）

```
backend/src/
├── service/
│   └── agent/
│       ├── state.py      # 6.2 Agent 状态定义
│       ├── tools.py      # 6.3 工具定义
│       ├── graph.py      # 6.4 图构建
│       └── runner.py     # 6.5 运行器
└── router/
    └── agent.py          # 6.5 API 路由
```

---

## 遇到的问题

| 日期 | 问题 | 解决 |
|------|------|------|

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| LangGraph | 构建有状态、多步骤的 LLM Agent |
| StateGraph | 状态机 + LLM 决策 |
| Tool Calling | LLM 调用外部工具（搜索/计算等） |
| ReAct | Reasoning + Acting 模式 |

---

## 下一步

→ [Phase 7：企业级功能](../Phase-07-Enterprise-Features/README.md)
