# Phase 8：部署与优化

## 阶段目标

1. 掌握 Docker 和 Docker Compose 部署
2. 理解生产环境配置要点
3. 掌握前端构建优化
4. 理解后端性能优化策略
5. 能够将项目部署到云服务器

## 学习内容

### 8.1 Docker 部署

**语析的 Docker 结构：**

```yaml
# docker-compose.yml 核心服务
services:
  web-dev:           # 前端开发服务
    build: ./web
    ports:
      - "5173:5173"

  api-dev:           # 后端开发服务
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql://...

  postgres:          # 数据库
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data

  minio:             # 文件存储
    image: minio/minio
    ports:
      - "9000:9000"
```

**Dockerfile 示例（后端）：**

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN pip install uv && uv sync --frozen

COPY . .

EXPOSE 8000

CMD ["uvicorn", "server.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 8.2 生产环境部署

```bash
# 使用生产配置启动
docker compose -f docker-compose.prod.yml up -d

# 主要配置差异
# 1. 使用 nginx 反向代理
# 2. HTTPS 证书配置
# 3. 资源限制（CPU/内存）
# 4. 日志管理
```

**Nginx 配置：**

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location / {
        proxy_pass http://web:5173;
    }

    location /api {
        proxy_pass http://api:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

### 8.3 前端构建优化

```javascript
// vite.config.js 优化配置
export default {
  build: {
    target: 'esnext',
    minify: 'terser',
    rollupOptions: {
      output: {
        manualChunks: {
          'vendor': ['vue', 'vue-router', 'pinia'],
          'editor': ['@tiptap/vue-3']
        }
      }
    }
  }
}
```

### 8.4 后端性能优化

**1. 数据库连接池：**

```python
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(
    DATABASE_URL,
    pool_size=20,        # 连接池大小
    max_overflow=10,     # 额外连接数
    pool_pre_ping=True   # 连接前检测
)
```

**2. Redis 缓存：**

```python
import redis

redis_client = redis.Redis(host='redis', port=6379)

def get_cached_result(key: str):
    cached = redis_client.get(key)
    if cached:
        return json.loads(cached)

    result = compute_result()
    redis_client.setex(key, 3600, json.dumps(result))  # 1小时过期
    return result
```

**3. 异步处理：**

```python
from celery import Celery

celery_app = Celery('tasks', broker='redis://redis:6379')

@celery_app.task
def process_document(file_id: str):
    # 文档解析等耗时任务
    ...
```

### 8.5 监控与日志

```python
# 结构化日志
import structlog

logger = structlog.get_logger()

logger.info("chat_request",
    user_id=user_id,
    message_length=len(message),
    duration_ms=elapsed
)
```

**关键监控指标：**
- API 响应时间（p50/p95/p99）
- 错误率
- LLM 调用延迟
- 向量检索延迟
- 活跃用户数

### 8.6 部署检查清单

- [ ] 生产环境使用 HTTPS
- [ ] 配置环境变量（禁止硬编码密钥）
- [ ] 设置资源限制（避免内存溢出）
- [ ] 配置日志轮转
- [ ] 开启数据库连接池
- [ ] 配置 CDN 加速静态资源
- [ ] 设置自动备份

## 实战任务

恭喜你完成所有基础阶段！

**最终实战项目：复刻语析的简化版 RAG 聊天系统**

包含以下模块：
1. ✅ FastAPI 后端 + 流式聊天 API
2. ✅ 文档上传 + 解析 + 分块
3. ✅ Embedding + 向量存储
4. ✅ RAG 检索 + 生成
5. ✅ Vue 前端聊天界面
6. ✅ Docker 一键部署

---

## 继续深入

学完本路线后，可继续探索：

1. **多智能体协作** — 多个 LangGraph 协同工作
2. **高级 RAG** — Query 改写、HyDE 等高级检索
3. **Fine-tuning** — 微调 Embedding 模型
4. **分布式部署** — Kubernetes 集群部署

---

## 参考资源

- [语析 GitHub 仓库](https://github.com/xerrors/Yuxi)
- [Docker 官方文档](https://docs.docker.com/)
- [FastAPI 生产部署](https://fastapi.tiangolo.com/zh/deployment/)
- [Vue 性能优化](https://vuejs.org/guide/best-practices/performance.html)
