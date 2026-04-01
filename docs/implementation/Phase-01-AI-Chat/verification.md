# Phase 1 验收标准

**验收方式：** 全部用 curl 命令行测试，无需浏览器

---

## 启动服务

```bash
# 终端 1：后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000

# 终端 2：前端（仅浏览器测试时需要）
cd D:\study\shizhan\fish-Rag\web
npm run dev
```

---

## API 验收测试

### 1. 健康检查

```bash
curl http://localhost:8000/health
```

**期望：** `{"status":"ok"}`

---

### 2. 非流式对话

```bash
curl -X POST http://localhost:8000/chat/ \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"\u4f60\u597d"}]}'
```

**期望：** 返回 JSON 含 `{"content": "...", "model": "DeepSeek-R1-0528-Qwen3-8B", "usage": {...}}`

---

### 3. 流式对话

```bash
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"\u4f60\u597d"}]}'
```

**期望：** SSE stream，每行是 `data: {"content": "..."}` 格式

---

### 4. 创建会话

```bash
curl -X POST http://localhost:8000/chat/session
```

**期望：** `{"session_id": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"}`

保存返回的 session_id，用于下面测试。

---

### 5. 列出所有会话

```bash
curl http://localhost:8000/chat/sessions
```

**期望：** `{"sessions": [{"session_id": "...", "title": "新会话", "message_count": 0, ...}]}`

---

### 6. 会话上下文对话（验证上下文）

把 `<session_id>` 替换为上面返回的真实 id：

```bash
curl -X POST http://localhost:8000/chat/session/<session_id> \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"\u6211\u53eb\u5f20\u4e09"}]}'
```

**期望：** 回答中能识别"张三"（即上下文生效）

---

### 7. 获取会话历史

```bash
curl http://localhost:8000/chat/session/<session_id>
```

**期望：** `{"session_id": "...", "messages": [...], "title": "我叫什么"}`

---

### 8. 会话上下文流式对话

```bash
curl -X POST http://localhost:8000/chat/session/<session_id>/stream \
  -H "Content-Type: application/json" \
  -d '{"messages":[{"role":"user","content":"\u4f60\u597d"}]}'
```

**期望：** SSE stream，data 逐条出现

---

### 9. 删除会话

```bash
curl -X DELETE http://localhost:8000/chat/session/<session_id>
```

**期望：** `{"message": "会话已删除"}`

再次访问该 session_id 应返回 404。

---

### 10. 再次列出确认删除

```bash
curl http://localhost:8000/chat/sessions
```

**期望：** 该 session_id 不在列表中

---

## 前端验收测试

打开 http://localhost:5173

### 11. 启动后会话列表同步

启动后侧边栏应显示后端已有的会话（如果有任何）

### 12. 新建会话

点击"新会话" → 侧边栏出现新会话 → 点击后切换到该会话

### 13. 流式输出

发送消息 → 消息内容应逐字出现（打字机效果），不是一次性显示

### 14. 会话/普通模式

切换工具栏的"会话"按钮 → 发送消息 → 确认模式切换生效

### 15. 上下文记忆

开启"会话"模式 → 发"我叫张三" → 再发"我叫什么" → 回答应识别张三

---

## 全部通过标准

- [ ] 步骤 1-10 curl 全部返回期望结果
- [ ] 步骤 11-15 前端行为全部正常
- [ ] 无 console.error
- [ ] 无 404/500 错误
