# Phase 6：智能体架构 - LangGraph

## 阶段目标

1. 理解 LangGraph 核心概念（State、Node、Edge）
2. 掌握如何使用 LangGraph 构建智能体
3. 理解多智能体协作原理
4. 能够构建一个基础的问答智能体

## 学习内容

### 6.1 LangGraph 核心概念

LangGraph 是 LangChain 生态的智能体编排框架，基于有向图组织智能体行为：

**核心概念：**

| 概念 | 说明 |
|------|------|
| **State** | 贯穿整个图的共享状态（dict） |
| **Node** | 图中的节点，代表一个操作/函数 |
| **Edge** | 节点之间的边，决定流转方向 |
| **Graph** | 由节点和边组成的有向图 |

### 6.2 最小 LangGraph 智能体

```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

# 1. 定义 State
class AgentState(TypedDict):
    messages: list[str]
    current_step: str

# 2. 定义 Node（节点）
def greet(state: AgentState) -> AgentState:
    return {"messages": ["你好！"], "current_step": "greeted"}

def ask_question(state: AgentState) -> AgentState:
    return {"messages": state["messages"] + ["请问有什么可以帮助你的？"]}

def farewell(state: AgentState) -> AgentState:
    return {"messages": state["messages"] + ["再见！"]}

# 3. 构建图
graph = StateGraph(AgentState)

graph.add_node("greet", greet)
graph.add_node("ask", ask_question)
graph.add_node("farewell", farewell)

# 4. 添加边
graph.add_edge(START, "greet")
graph.add_edge("greet", "ask")
graph.add_edge("ask", "farewell")
graph.add_edge("farewell", END)

# 5. 编译并运行
app = graph.compile()
result = app.invoke({"messages": [], "current_step": ""})
```

### 6.3 带条件的智能体

```python
from langgraph.graph import Route

def should_continue(state: AgentState) -> str:
    """根据条件决定下一步"""
    if len(state["messages"]) > 3:
        return "end"
    return "continue"

# 条件边
graph.add_conditional_edges(
    "ask",
    should_continue,
    {
        "end": END,
        "continue": "ask"  # 循环
    }
)
```

### 6.4 RAG 智能体实现

```python
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class RAGState(TypedDict):
    question: str
    context: list[str]
    answer: str
    steps: list[str]

def retrieve(state: RAGState) -> RAGState:
    """检索相关文档"""
    question = state["question"]
    docs = vector_search(question, top_k=5)
    return {"context": docs, "steps": state["steps"] + ["retrieve"]}

def generate(state: RAGState) -> RAGState:
    """基于上下文生成回答"""
    prompt = f"问题：{state['question']}\n\n上下文：\n"
    prompt += "\n".join(state["context"])
    answer = llm.call(prompt)
    return {"answer": answer, "steps": state["steps"] + ["generate"]}

# 构建图
graph = StateGraph(RAGState)
graph.add_node("retrieve", retrieve)
graph.add_node("generate", generate)

graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

app = graph.compile()

# 运行
result = app.invoke({
    "question": "用户的问题",
    "context": [],
    "answer": "",
    "steps": []
})
```

### 6.5 语析的智能体架构

```
backend/package/yuxi/agents/
├── graph/              # LangGraph 图定义
│   ├── compiler.py    # 图编译
│   └── state.py       # State 定义
├── nodes/             # 节点实现
│   ├── chat_node.py   # 聊天节点
│   ├── tool_node.py   # 工具调用节点
│   └── rag_node.py    # RAG 检索节点
├── tools/             # 工具定义
└── middleware/        # 中间件
```

### 6.6 多智能体协作

```
用户
  ↓
主智能体（Coordinator）
  ↓
├── RAG 智能体 → 检索知识库
├── 图谱智能体 → 查询知识图谱
└── 工具智能体 → 执行特定任务
  ↓
主智能体汇总结果
  ↓
返回用户
```

## 实践任务

- [ ] 安装 LangGraph：`pip install langgraph`
- [ ] 实现一个简单的三节点对话图
- [ ] 实现带条件判断的循环图
- [ ] 实现完整的 RAG 问答图

---

## 下一步

进入 [Phase 7：企业级功能](./Phase-07-Enterprise-Features.md)

---

## 扩展学习

- [LangGraph 官方文档](https://langchain-ai.github.io/langgraph/)
- [LangGraph 中文文档](https://www.lanchain.org.cn/docs/langgraph)
- [LangGraph 示例合集](https://github.com/langchain-ai/langgraph-examples)
