# Phase 3 验收标准

---

## 启动服务

```bash
# 终端 1: 后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000

# 终端 2: BGE
docker run -d -p 8001:8000 imton/bge-large-zh:latest
```

---

## 前置条件

```bash
# 上传测试文档
curl -X POST http://localhost:8000/documents/upload -F "file=@D:\study\shizhan\test.txt"
```

---

## API 验收测试

### 1. RAG 流式问答

```bash
curl -X POST http://localhost:8000/rag/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "RAG 是什么", "stream": true}'
```

**期望：** SSE 流式返回回答（`data: {"content":"...","done":false}` 多次 + `data: {"done":true}` 结束）

---

### 2. RAG 非流式问答

```bash
curl -X POST http://localhost:8000/rag/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "RAG 是什么", "stream": false}'
```

**期望：** JSON 返回完整回答

---

### 3. 检索结果验证

在 RAG 回答中应该能反映出已上传文档的内容。

---

## 全部通过标准

- [ ] RAG 流式输出正常
- [ ] 回答内容与文档相关
- [ ] 前端 RAG 模式切换正常
