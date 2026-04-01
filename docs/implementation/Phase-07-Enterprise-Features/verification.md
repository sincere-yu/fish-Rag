# Phase 7 验收标准

---

## 启动服务

```bash
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000
```

---

## API 验收测试

### 1. 登录获取 Token

```bash
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin"}'
```

**期望：** 返回 JWT access_token

---

### 2. 带 Token 访问受保护接口

```bash
curl -X POST http://localhost:8000/documents/upload \
  -H "Authorization: Bearer <token>" \
  -F "file=@README.md"
```

**期望：** 返回上传结果

---

### 3. 无 Token 访问被拒绝

```bash
curl -X POST http://localhost:8000/documents/upload -F "file=@README.md"
```

**期望：** 401 Unauthorized

---

### 4. 审计日志验证

```bash
cat D:\study\shizhan\fish-Rag\backend\data\logs\audit.log
```

**期望：** 包含时间戳、用户、操作、状态码

---

## 全部通过标准

- [ ] 登录返回 JWT
- [ ] 带 Token 可访问受保护接口
- [ ] 无 Token 被拒绝
- [ ] 审计日志正常写入
