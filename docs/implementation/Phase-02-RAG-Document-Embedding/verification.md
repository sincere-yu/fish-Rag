# Phase 2 验收标准

**验收方式：** 全部用 curl 命令行测试，无需浏览器

---

## 启动服务

```bash
# 终端 1：后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000

# BGE Embedding 服务（终端 2）
# 如使用本地 BGE 服务，确保启动在 8001 端口
```

---

## 前置依赖

### BGE 服务启动（如未启动）

```bash
cd D:\study\shizhan\fish-Rag\backend
# 使用 Docker 启动 BGE
docker run -d -p 8001:8000 \
  -v /path/to/bge/model:/model \
  imton/bge-large-zh:latest
```

---

## API 验收测试

### 1. 健康检查

```bash
curl http://localhost:8000/health
```

**期望：** `{"status":"ok"}`

---

### 2. 上传 TXT 文档

创建测试文件：

```bash
echo "这是一段测试文本。RAG 是检索增强生成技术。" > D:\study\shizhan\test.txt
```

```bash
curl -X POST http://localhost:8000/documents/upload \
  -F "file=@D:\study\shizhan\test.txt"
```

**期望：** `{"id":"xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx","chunks":1,"message":"上传成功"}`

保存返回的 `id`。

---

### 3. 上传 MD 文档

```bash
curl -X POST http://localhost:8000/documents/upload \
  -F "file=@D:\study\shizhan\fish-Rag\README.md"
```

**期望：** 返回 upload 响应，chunks > 0

---

### 4. 检索文档

```bash
curl -X POST http://localhost:8000/documents/search \
  -H "Content-Type: application/json" \
  -d '{"query": "RAG", "top_k": 3}'
```

**期望：**
```json
{
  "documents": [
    {"id": "...", "content": "...RAG...", "source": "test.txt", "chunk_index": 0}
  ],
  "distances": [0.123]
}
```

---

### 5. 检索空结果

```bash
curl -X POST http://localhost:8000/documents/search \
  -H "Content-Type: application/json" \
  -d '{"query": "完全不存在的关键词xyz123", "top_k": 3}'
```

**期望：** `{"documents": [], "distances": []}`

---

### 6. 删除文档

把 `<doc_id>` 替换为上面返回的真实 id：

```bash
curl -X DELETE http://localhost:8000/documents/<doc_id>
```

**期望：** `{"message": "删除成功"}`

---

### 7. 确认删除

再次检索该文档的内容，应该不在结果中：

```bash
curl -X POST http://localhost:8000/documents/search \
  -H "Content-Type: application/json" \
  -d '{"query": "RAG", "top_k": 3}'
```

**期望：** 返回结果中不包含已删除的 doc_id

---

## 全部通过标准

- [ ] 步骤 1-7 curl 全部返回期望结果
- [ ] BGE 服务正常响应（步骤 4-5 需要）
- [ ] 无 500 错误

---

## 知识点检查清单

- [ ] 理解 Parser → Chunk → Embed → Store 的完整流程
- [ ] 理解 Chroma 持久化存储机制
- [ ] 理解固定长度分块 + overlap 的语义保持原理
- [ ] 理解 Embedding API 的请求/响应格式
