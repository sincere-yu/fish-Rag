# Phase 5：知识图谱集成

## 阶段目标

1. 理解知识图谱的基本概念（实体、关系、属性）
2. 掌握 LightRAG 的核心原理
3. 能够将知识图谱与 RAG 结合
4. 理解图谱可视化原理

## 学习内容

### 5.1 知识图谱基础

**什么是知识图谱？**

知识图谱是一种用图结构表示知识的技术：

```
实体（Entity）— 关系（Relation）— 实体（Entity）

例如：
    张三 — 住在 — 北京
    北京 — 是 — 中国首都
    张三 — 喜欢 — 李四
```

**核心概念：**

| 概念 | 说明 | 示例 |
|------|------|------|
| 实体 | 现实世界的事物 | 张三、北京 |
| 关系 | 实体间的联系 | 住在、是 |
| 属性 | 实体的特征 | 姓名、面积 |
| 三元组 | 基本存储单元 | (张三, 住在, 北京) |

### 5.2 LightRAG 原理

LightRAG 是轻量级的 RAG + 知识图谱方案：

**核心特点：**
- 将文本转化为知识图谱
- 支持基于图谱的检索
- 可视化展示图谱

**工作流程：**

```
文档 → LLM 提取实体/关系 → 构建图谱
                          ↓
用户查询 → 图谱检索 → 获取相关实体
                          ↓
        → 子图展开 → 上下文 → LLM 生成
```

**源码结构（语析）：**

```
backend/package/yuxi/knowledge/
├── graph/              # 图谱相关
│   ├── extractor.py    # 实体抽取
│   ├── graph_store.py  # 图存储
│   └── query.py        # 图查询
```

### 5.3 实体抽取实现

```python
from pydantic import BaseModel
from typing import List

class Entity(BaseModel):
    name: str
    type: str
    description: str

class Relation(BaseModel):
    source: str
    target: str
    relation: str

async def extract_entities(text: str) -> tuple[List[Entity], List[Relation]]:
    prompt = f"""从以下文本中提取实体和关系：

文本：{text}

要求：
1. 提取主要实体（人名、地名、机构名等）
2. 提取实体之间的关系
3. 返回 JSON 格式
"""

    # 调用 LLM 提取
    response = await llm.acall(prompt)
    # 解析 response，返回实体和关系列表
    return entities, relations
```

### 5.4 图谱存储

```python
import networkx as nx

class GraphStore:
    def __init__(self):
        self.graph = nx.MultiDiGraph()

    def add_entity(self, entity: Entity):
        self.graph.add_node(
            entity.name,
            type=entity.type,
            description=entity.description
        )

    def add_relation(self, relation: Relation):
        self.graph.add_edge(
            relation.source,
            relation.target,
            relation=relation.relation
        )

    def get_neighbors(self, entity: str, depth: int = 2) -> list[str]:
        """获取实体的邻居节点"""
        return list(nx.single_source_shortest_path_length(
            self.graph, entity, cutoff=depth
        ).keys())

    def visualize(self):
        """返回图数据用于可视化"""
        return {
            'nodes': [
                {'id': n, **d}
                for n, d in self.graph.nodes(data=True)
            ],
            'edges': [
                {'source': u, 'target': v, **d}
                for u, v, d in self.graph.edges(data=True)
            ]
        }
```

### 5.5 图谱可视化

前端使用 D3.js 或 AntV G6 渲染图谱：

```javascript
// 使用 D3.js 简单示例
const svg = d3.select('#graph')

const simulation = d3.forceSimulation(nodes)
  .force('link', d3.forceLink(edges).id(d => d.id))
  .force('charge', d3.forceManyBody())

simulation.on('tick', () => {
  // 更新节点位置
})
```

语析使用 AntV G6 作为图谱可视化方案。

### 5.6 图谱 + RAG 融合检索

```python
async def hybrid_retrieval(query: str, top_k: int = 5):
    # 1. 向量检索
    vector_results = await vector_search(query, top_k)

    # 2. 关键词检索
    keyword_results = await keyword_search(query, top_k)

    # 3. 图谱检索
    # 3.1 从查询中提取实体
    query_entities = await extract_entities(query)
    # 3.2 获取相关子图
    graph_context = await get_graph_context(query_entities)

    # 4. 融合结果
    combined = merge_results(
        vector_results,
        keyword_results,
        graph_context
    )

    return combined
```

## 实践任务

- [ ] 理解 NetworkX 的基本使用
- [ ] 实现简单的实体抽取（用 LLM API）
- [ ] 构建一个小规模知识图谱
- [ ] 实现图谱可视化组件

---

## 下一步

进入 [Phase 6：智能体架构 - LangGraph](./Phase-06-LangGraph-Agent.md)

---

## 扩展学习

- [LightRAG 论文](https://arxiv.org/abs/2410.05779)
- [NetworkX 文档](https://networkx.org/documentation/stable/)
- [AntV G6 图可视化](https://g6.antv.antgroup.com/)
