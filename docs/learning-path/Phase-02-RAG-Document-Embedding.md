# Phase 2：RAG 核心 - 文档解析 + Embedding

## 阶段目标

1. 理解 RAG（检索增强生成）的完整流程
2. 掌握多格式文档解析（PDF/Word/Markdown/TXT）
3. 理解文本分块（Chunking）策略
4. 掌握 Embedding 向量化原理和向量数据库
5. 能够实现一个完整的文档处理流程

## 学习内容

### 2.1 RAG 完整流程

```
用户上传文档
    ↓
文档解析（PDF/Word → 文本）
    ↓
文本分块（Chunking）
    ↓
Embedding 向量化
    ↓
存储到向量数据库
    ↓
用户提问
    ↓
检索相似文本块
    ↓
组装 Prompt（问题 + 上下文）
    ↓
LLM 生成回答
```

### 2.2 文档解析

**支持的文件格式：**

| 格式 | Python 库 | 特点 |
|------|-----------|------|
| TXT | 内置 | 直接读取 |
| PDF | PyMuPDF, pdfplumber | 需要 OCR 处理图片 |
| Word | python-docx | 表格处理复杂 |
| Markdown | 内置 | 直接读取 |
| HTML | BeautifulSoup | 需要清理标签 |

**语析使用的解析方案：**
- `docling` - 解析 Office 文件
- `PyMuPDF` - PDF 解析
- 自定义 Parser 架构

**简单实现示例：**

```python
from pathlib import Path

def parse_document(file_path: str) -> str:
    suffix = Path(file_path).suffix.lower()

    if suffix == '.txt' or suffix == '.md':
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    elif suffix == '.pdf':
        import fitz  # PyMuPDF
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text

    elif suffix == '.docx':
        from docx import Document
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])

    return ""
```

### 2.3 文本分块（Chunking）

**为什么需要分块？**
- LLM 有上下文长度限制
- 小的文本块检索更精准
- 方便匹配用户问题的语义

**常用分块策略：**

```python
def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks
```

**分块策略对比：**

| 策略 | 优点 | 缺点 |
|------|------|------|
| 固定长度 | 简单 | 可能切断句子 |
| 句子分割 | 语义完整 | 块大小不一 |
| 语义分割 | 主题一致 | 实现复杂 |
| 递归分块 | 平衡好坏 | 需要调参 |

### 2.4 Embedding 向量化

**Embedding 是什么？**
- 将文本转为固定长度的向量
- 语义相似的文本，向量也相似
- 用于计算文本相似度

**常用 Embedding 模型：**

| 模型 | 提供商 | 特点 |
|------|--------|------|
| text-embedding-ada-002 | OpenAI | 效果好，收费 |
| text-embedding-3-small | OpenAI | 新版，效果好 |
| BGE | 阿里 | 开源，中文好 |
| Jina Embedding | Jina | 开源，中文好 |

**使用示例：**

```python
from openai import OpenAI

client = OpenAI()

def embed_text(text: str) -> list[float]:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding
```

### 2.5 向量数据库

**常见向量数据库：**

| 数据库 | 特点 | 部署方式 |
|--------|------|----------|
| Chroma | 轻量，Python 原生 | 本地 |
| Qdrant | 高性能，Rust | Docker |
| Milvus | 企业级，大规模 | K8s |
| pgvector | 基于 PostgreSQL | Docker |
| FAISS | Facebook 开源 | 本地 |

**最简单的选择：Chroma（适合学习）**

```python
import chromadb

client = chromadb.Client()
collection = client.create_collection("knowledge")

# 添加文档
collection.add(
    documents=["文本内容1", "文本内容2"],
    embeddings=[[0.1, 0.2, ...], [0.3, 0.4, ...]],
    ids=["id1", "id2"]
)

# 检索
results = collection.query(
    query_embeddings=[[0.1, 0.2, ...]],
    n_results=3
)
```

### 2.6 语析知识库模块分析

阅读语析源码，理解其实现：

1. `backend/package/yuxi/knowledge/parser/` - 文档解析
2. `backend/package/yuxi/knowledge/chunk/` - 分块策略
3. `backend/package/yuxi/knowledge/retrieval/` - 检索逻辑

## 实践任务

- [ ] 实现一个简单的文档解析器（支持 TXT/MD/PDF）
- [ ] 实现固定长度分块函数
- [ ] 使用 Embedding API 对文本向量化
- [ ] 使用 Chroma 实现文档的存储和检索

---

## 下一步

进入 [Phase 3：RAG 核心 - 向量检索 + 生成](./Phase-03-RAG-Retrieval-Generation.md)

---

## 扩展学习

- [RAGFlow 文档解析策略](https://github.com/infiniflow/ragflow)
- [Chroma 向量数据库文档](https://docs.trychroma.com/)
- [BGE Embedding 模型](https://github.com/flagbrew/pkuseg-python)
