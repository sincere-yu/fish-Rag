# Phase 7：企业级功能

## 阶段目标

1. 理解企业级应用必备功能
2. 掌握用户权限管理体系
3. 掌握文件上传与管理
4. 理解 MCP（Model Context Protocol）协议
5. 理解 Skills 插件系统

## 学习内容

### 7.1 企业级功能概览

| 功能 | 说明 | 语析中的模块 |
|------|------|-------------|
| 用户管理 | 注册、登录、角色 | `models/user.py` |
| 权限管理 | RBAC 权限控制 | `models/permission.py` |
| 知识库管理 | 多知识库、共享 | `knowledge/` |
| 文件上传 | 大文件、分片上传 | `storage/` |
| MCP 支持 | 外部工具集成 | `plugins/mcp/` |
| Skills | 自定义技能扩展 | `plugins/skills/` |
| API Key | 外部系统集成 | `services/api_key.py` |

### 7.2 用户权限管理

**RBAC 模型：**

```
用户 ——— 角色 ——— 权限
  │        │
  │        └── 管理员（创建、删除、配置）
  │        └── 普通用户（使用知识库、聊天）
  │        └── 访客（只读）
```

**实现示例：**

```python
from enum import Enum
from pydantic import BaseModel

class Role(str, Enum):
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"

class Permission(str, Enum):
    KNOWLEDGE_CREATE = "knowledge:create"
    KNOWLEDGE_DELETE = "knowledge:delete"
    CHAT_ACCESS = "chat:access"
    SETTINGS_VIEW = "settings:view"

class User(BaseModel):
    id: str
    username: str
    role: Role
    permissions: list[Permission]

def check_permission(user: User, permission: Permission) -> bool:
    if user.role == Role.ADMIN:
        return True
    return permission in user.permissions
```

### 7.3 文件上传系统

语析使用 MinIO（类 S3 对象存储）：

```python
import minio
from fastapi import UploadFile

client = minio.MinioClient()

async def upload_file(file: UploadFile, user_id: str):
    # 生成唯一文件名
    file_id = uuid4()
    extension = Path(file.filename).suffix
    object_name = f"{user_id}/{file_id}{extension}"

    # 读取文件内容
    content = await file.read()

    # 上传到 MinIO
    client.put_object(
        bucket_name="uploads",
        object_name=object_name,
        data=content,
        length=len(content)
    )

    return {
        "file_id": file_id,
        "object_name": object_name,
        "url": client.get_presigned_url(object_name)
    }
```

### 7.4 MCP（Model Context Protocol）

MCP 是一种让 AI 模型调用外部工具的标准协议：

**MCP Server 示例：**

```python
from mcp.server import MCPServer
from mcp.types import Tool

server = MCPServer("my-server")

@server.tool(name="search_database", description="搜索数据库")
def search_database(query: str) -> list[dict]:
    return db.execute(query)

# 启动服务器
server.run()
```

### 7.5 Skills 插件系统

Skills 是可复用的 AI 技能包：

```python
class Skill:
    name: str
    description: str
    parameters: list[Parameter]
    handler: callable

# 示例：报告生成 Skill
report_skill = Skill(
    name="reporter",
    description="生成数据分析报告",
    parameters=[
        Parameter("data_source", str, "数据源名称"),
        Parameter("format", str, "报告格式：pdf/html")
    ],
    handler=generate_report
)
```

### 7.6 API Key 认证

```python
from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key")

async def verify_api_key(api_key: str = Security(api_key_header)):
    key = await db.api_keys.find_one({"key": api_key, "active": True})
    if not key:
        raise HTTPException(status_code=403, detail="无效的 API Key")
    return key["user_id"]

@app.post("/api/chat")
async def chat(message: str, user_id: str = Security(verify_api_key)):
    # 处理聊天请求
    ...
```

## 实践任务

- [ ] 设计并实现简单的用户权限系统
- [ ] 实现文件上传接口（可简化使用本地存储）
- [ ] 了解 MCP 协议的基本用法

---

## 下一步

进入 [Phase 8：部署与优化](./Phase-08-Deployment.md)

---

## 扩展学习

- [MinIO 对象存储](https://min.io/)
- [MCP 协议规范](https://modelcontextprotocol.io/)
- [RBAC 权限设计](https://en.wikipedia.org/wiki/Role-based_access_control)
