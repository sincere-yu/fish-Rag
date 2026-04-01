# Phase 4：前端增强 - 知识库问答 UI

**目标：** 完善前端 UI，实现文档上传、检索历史、RAG 模式切换
**预计时间：** 1 天
**前置知识：** Phase 1 + Phase 3 完成
**代码位置：** `D:\study\shizhan\fish-Rag\web`

---

## 任务清单

| # | 任务 | 状态 | 文件 |
|---|------|------|------|
| 4.1 | 文档上传组件 | ⬜ | tasks/4.1-upload-component.md |
| 4.2 | 检索历史面板 | ⬜ | tasks/4.2-search-history.md |
| 4.3 | RAG 模式切换 UI | ⬜ | tasks/4.3-rag-mode-ui.md |
| 4.4 | 消息类型区分 | ⬜ | tasks/4.4-message-types.md |
| 4.5 | 验收 | ⬜ | verification.md |

---

## 项目结构（新增）

```
web/src/
├── components/
│   ├── ChatRoom.vue      # 4.3 RAG 模式切换
│   ├── UploadPanel.vue   # 4.1 文档上传
│   └── SearchHistory.vue # 4.2 检索历史
├── api/
│   ├── chat.js           # 已完成
│   ├── rag.js            # 已完成
│   └── document.js       # 4.1 文档上传 API
```

---

## 本阶段知识点

| 概念 | 说明 |
|------|------|
| 文件上传 | `FormData` + `multipart/form-data` |
| 组件拆分 | ChatRoom → UploadPanel + SearchHistory |
| 模式状态 | 普通/会话/RAG 三种模式的状态管理 |
