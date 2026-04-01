# Phase 0：基础环境准备

## 阶段目标

1. 理解语析项目整体架构
2. 搭建本地开发环境（Docker + Python + Node.js）
3. 能够启动项目并访问前端界面
4. 理解前后端代码组织方式

## 学习内容

### 0.1 项目架构认知

```
Yuxi-main/
├── backend/              # FastAPI 后端
│   ├── package/yuxi/     # 核心业务代码
│   │   ├── agents/       # 智能体模块
│   │   ├── knowledge/     # 知识库/RAG 模块
│   │   ├── models/       # 数据模型
│   │   ├── services/     # 业务服务层
│   │   ├── repositories/ # 数据访问层
│   │   ├── storage/      # 文件存储
│   │   ├── plugins/      # 插件系统
│   │   └── config/       # 配置管理
│   └── server/           # 服务器入口
│
├── web/                  # Vue 前端
│   └── src/
│       ├── apis/         # API 接口定义
│       ├── components/   # 组件
│       ├── views/        # 页面
│       └── stores/       # 状态管理
│
├── docker/               # Docker 配置
├── docs/                 # 文档
└── scripts/              # 脚本
```

### 0.2 核心技术栈

| 技术 | 用途 | 学习资源 |
|------|------|----------|
| FastAPI | Python Web 框架 | fastapi.tiangolo.com |
| LangGraph | 智能体编排 | python.langchain.com/docs/langgraph |
| LightRAG | 知识图谱 | github.com/HKUDS/LightRAG |
| Vue 3 | 前端框架 | vuejs.org |
| Docker | 容器化部署 | docker.com |

### 0.3 环境检查清单

在开始之前，确认以下工具已安装：

```bash
# 检查 Python 版本（需要 3.12+）
python --version

# 检查 Node.js 版本（需要 18+）
node --version

# 检查 Docker 版本
docker --version
docker compose version

# 检查 pnpm（前端包管理器）
pnpm --version
```

### 0.4 项目初始化

```bash
# 1. 进入项目目录
cd Yuxi-main

# 2. Linux/macOS 执行
./scripts/init.sh

# 3. Windows PowerShell 执行
.\scripts\init.ps1

# 4. 启动项目
docker compose up --build

# 5. 访问前端
# 浏览器打开 http://localhost:5173
```

### 0.5 理解代码结构

启动项目后，回答以下问题验证理解：

1. 前端代码在哪个目录？
2. 后端 API 接口在哪个目录？
3. Docker 配置文件有哪些？
4. 知识库相关代码在哪个模块？

---

## 实践任务

- [ ] 完成环境搭建，项目能正常启动
- [ ] 访问前端界面，熟悉功能菜单
- [ ] 找到后端的聊天接口代码位置
- [ ] 找到前端的聊天组件代码位置

---

## 下一步

进入 [Phase 1：FastAPI 基础 + 聊天接口](./Phase-01-FastAPI-Chat.md)

---

## 需要帮助？

如果在环境准备阶段遇到问题：
1. 检查 Docker 是否正常运行
2. 查看容器日志：`docker logs <container-name> --tail 100`
3. 检查端口是否被占用：5173（前端）、8000（后端）
