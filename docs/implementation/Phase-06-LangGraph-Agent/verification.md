# Phase 6 验收标准

**验收方式：** curl 命令行测试

---

## 启动服务

```bash
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000
```

---

## API 验收测试

### 1. Agent 对话

```bash
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "你好"}'
```

**期望：** SSE 流式响应

---

### 2. 带工具调用的对话

```bash
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "帮我搜索知识库里关于RAG的内容"}'
```

**期望：** Agent 自动调用 search_knowledge_base 工具

---

### 3. 计算器工具

```bash
curl -X POST http://localhost:8000/agent/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "计算 123 * 456"}'
```

**期望：** Agent 调用 calculator 工具返回结果

---

## 全部通过标准

- [ ] 普通对话正常
- [ ] Agent 自动调用工具
- [ ] 多轮对话状态保持
