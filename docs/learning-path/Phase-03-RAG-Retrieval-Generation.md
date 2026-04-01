# Phase 3：RAG 核心 - 向量检索 + 生成

## 阶段目标

1. 掌握向量检索的核心算法（余弦相似度、点积等）
2. 理解 RAG 检索优化策略（Rerank、混合检索）
3. 掌握 Prompt 组装技巧
4. 能够实现完整的 RAG 问答链路
5. 理解检索与生成如何协同工作

## 学习内容

### 3.1 向量检索原理

**相似度度量：**

```python
import numpy as np

def cosine_similarity(a: list[float], b: list[float]) -> float:
    a = np.array(a)
    b = np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def dot_product(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))
```

**检索过程：**

```
用户问题 → Embedding → 向量
    ↓
向量数据库检索 → Top-K 最相似文档
    ↓
组装 Prompt
    ↓
LLM 生成回答
```

### 3.2 检索优化策略

**1. Top-K 检索**

```python
results = collection.query(
    query_embeddings=[query_vector],
    n_results=10  # 检索更多候选
)
```

**2. Rerank（重排序）**

- 第一阶段：快速向量检索，返回 Top-20
- 第二阶段：用更精准的模型重排序，返回 Top-5
- 常用 Rerank 模型：Cohere、Jina Rerank

```python
from cohere import Client

co = Client(api_key="your-key")

def rerank(query: str, documents: list[str], top_n: int = 5):
    results = co.rerank(
        model="rerank-multilingual-v2.0",
        query=query,
        documents=documents,
        top_n=top_n
    )
    return results.results
```

**3. 混合检索**

- 向量检索（语义相似）
- 关键词检索（BM25）
- 两者结合，互补优缺点

### 3.3 Prompt 组装

**RAG Prompt 模板：**

```python
RAG_PROMPT = """你是一个问答助手。请根据以下参考文档回答用户的问题。

参考文档：
{context}

用户问题：{question}

要求：
1. 只根据参考文档回答，不要编造答案
2. 如果找不到答案，直接说"我不知道"
3. 回答要简洁明了
"""
```

**多文档上下文组装：**

```python
def build_context(documents: list[dict]) -> str:
    context = ""
    for i, doc in enumerate(documents, 1):
        context += f"【文档 {i}】\n{doc['content']}\n\n"
    return context

def assemble_prompt(question: str, documents: list[dict]) -> str:
    context = build_context(documents)
    return RAG_PROMPT.format(context=context, question=question)
```

### 3.4 完整 RAG 问答流程

```python
async def rag_qa(question: str):
    # 1. 问题向量化
    query_vector = embed_text(question)

    # 2. 向量检索
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=5
    )

    # 3. 获取相关文档
    documents = [
        {"content": doc, "id": doc_id}
        for doc, doc_id in zip(results['documents'], results['ids'])
    ]

    # 4. 组装 Prompt
    prompt = assemble_prompt(question, documents)

    # 5. 调用 LLM 生成
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
```

### 3.5 完整 RAG 流程图

```
┌─────────────────────────────────────────────────────────────┐
│                      RAG 检索增强生成                         │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│   ┌──────────┐    ┌──────────┐    ┌──────────────────┐    │
│   │ 上传文档  │ →  │ 解析文档  │ →  │  分块 (Chunking)  │    │
│   └──────────┘    └──────────┘    └────────┬─────────┘    │
│                                             ↓               │
│   ┌──────────┐    ┌──────────┐    ┌──────────────────┐    │
│   │ 返回回答  │ ←  │ LLM 生成  │ ←  │  组装 Prompt     │    │
│   └──────────┘    └──────────┘    └────────┬─────────┘    │
│                                             ↑               │
│   ┌──────────┐    ┌──────────┐    ┌──────────────────┐    │
│   │ Top-K   │ ←  │ 相似度   │ ←  │  Embedding 查询  │    │
│   │ 文档    │    │ 计算     │    │  向量            │    │
│   └──────────┘    └──────────┘    └──────────────────┘    │
│                                             ↑               │
│                                    ┌──────────────────┐    │
│                                    │  用户提问向量化   │    │
│                                    └──────────────────┘    │
│                                             ↑               │
│                                    ┌──────────────────┐    │
│                                    │  用户提问        │    │
│                                    └──────────────────┘    │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

## 实践任务

- [ ] 实现完整的 RAG 问答函数
- [ ] 添加 Top-K 检索参数
- [ ] 实现 Rerank 功能（如有条件）
- [ ] 优化 Prompt 模板，提高回答质量

---

## 下一步

进入 [Phase 4：前端基础 - Vue 聊天界面](./Phase-04-Frontend-Chat-UI.md)

---

## 扩展学习

- [Cohere Rerank 文档](https://docs.cohere.com/docs/rerank)
- [LangChain RAG 教程](https://python.langchain.com/docs/tutorials/rag/)
- [RAG 评估方法 RAGAS](https://docs.ragas.io/)
