# Phase 8 验收标准

---

## 启动服务

```bash
cd D:\study\shizhan\fish-Rag

# 构建并启动所有服务
docker-compose up -d --build

# 查看状态
docker-compose ps
```

---

## 验收测试

### 1. 所有容器正常运行

```bash
docker-compose ps
```

**期望：** frontend / backend / db / neo4j / bge 均为 Up 状态

---

### 2. 前端可访问

```bash
curl http://localhost:5173
```

**期望：** 返回 HTML 首页

---

### 3. 后端 API 可用

```bash
curl http://localhost:8000/health
```

**期望：** `{"status":"ok"}`

---

### 4. Nginx 代理（如果有）

```bash
curl http://localhost/api/health
```

**期望：** 返回后端健康检查结果

---

## 全部通过标准

- [ ] `docker-compose up -d` 成功
- [ ] 所有容器状态为 Up
- [ ] 前端页面正常加载
- [ ] 后端 API 响应正常
- [ ] 无容器重启循环
