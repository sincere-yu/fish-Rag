# Phase 5 验收标准

**验收方式：** curl 命令行测试

---

## 启动服务

```bash
# Neo4j (Docker)
docker start neo4j

# 后端
cd D:\study\shizhan\fish-Rag\backend
uv run uvicorn src.main:app --reload --port 8000
```

---

## API 验收测试

### 1. 知识抽取

```bash
curl -X POST http://localhost:8000/kg/extract \
  -H "Content-Type: application/json" \
  -d '{"text": "张三在北京的百度公司工作，李四是他的同事"}'
```

**期望：** 返回抽取的实体和关系列表

---

### 2. 图谱查询（Neo4j Browser）

打开 http://localhost:7474 ，执行：

```cypher
MATCH (a)-[r]->(b) RETURN a, r, b
```

**期望：** 看到张三、百度、李斯 等节点和关系

---

### 3. 图谱问答

```bash
curl -X POST http://localhost:8000/kg/qa \
  -H "Content-Type: application/json" \
  -d '{"query": "张三在哪里工作？"}'
```

**期望：** 返回基于图谱知识的回答

---

## 全部通过标准

- [ ] 实体抽取正常
- [ ] 关系抽取正常
- [ ] Neo4j 中可查到数据
- [ ] 图谱问答有合理回答
