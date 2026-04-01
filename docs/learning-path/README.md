# 语析 (Yuxi) 项目学习路线图

> 本文档规划了从零基础到实战复现语析项目的完整学习路径

## 项目简介

**语析** 是一个基于大模型的知识库与知识图谱智能体开发平台，核心技术栈：
- **前端**：Vue 3 + Vite + TypeScript
- **后端**：FastAPI + Python 3.12+
- **智能体**：LangGraph v1
- **知识库**：RAG + LightRAG（知识图谱）
- **部署**：Docker Compose

---

## 学习阶段总览

| 阶段 | 内容 | 目标 |
|------|------|------|
| **Phase 0** | 基础环境准备 | 搭建开发环境，理解项目结构 |
| **Phase 1** | FastAPI 基础 + 聊天接口 | 掌握后端接口开发，流式响应 |
| **Phase 2** | RAG 核心：文档解析 + Embedding | 理解 RAG 数据处理流程 |
| **Phase 3** | RAG 核心：向量检索 + 生成 | 实现完整 RAG 问答链路 |
| **Phase 4** | 前端基础：Vue 聊天界面 | 掌握前端对话 UI 开发 |
| **Phase 5** | 知识图谱集成 | 集成 LightRAG，图谱可视化 |
| **Phase 6** | 智能体架构 | 集成 LangGraph，多智能体 |
| **Phase 7** | 企业级功能 | 权限管理、文件上传、MCP 等 |
| **Phase 8** | 部署与优化 | Docker 部署，生产环境优化 |

---

## 会话管理

**当前会话 ID**：`D:\study\shizhan`（项目根目录）

> 后续在终端恢复对话时，确保工作目录为 `D:\study\shizhan`，对话历史会自动关联。

---

## 开始学习

进入 [Phase 0：环境准备](./Phase-00-Environment.md)
