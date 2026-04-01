# Phase 4：前端基础 - Vue 聊天界面

## 阶段目标

1. 理解 Vue 3 核心概念（响应式、组件、组合式 API）
2. 掌握前端项目结构
3. 能够开发一个简单的聊天界面
4. 理解前端如何调用后端 API
5. 掌握流式响应的前端实现

## 学习内容

### 4.1 Vue 3 核心概念

**选项式 vs 组合式 API：**

```vue
<!-- 选项式 API -->
<script>
export default {
  data() {
    return { message: 'Hello' }
  },
  methods: {
    handleClick() {
      this.message = 'Clicked!'
    }
  }
}
</script>

<!-- 组合式 API（推荐） -->
<script setup>
import { ref } from 'vue'

const message = ref('Hello')

function handleClick() {
  message.value = 'Clicked!'
}
</script>
```

**核心概念：**

| 概念 | 说明 | 关键字 |
|------|------|--------|
| 响应式 | 数据变化自动更新 UI | `ref`, `reactive` |
| 组件 | 可复用的 UI 单元 | `.vue` 文件 |
| 组合式 | 逻辑复用机制 | `composables` |
| 路由 | 页面导航 | `vue-router` |
| 状态 | 全局数据管理 | `pinia` |

### 4.2 前端项目结构（语析）

```
web/src/
├── apis/              # API 接口定义
│   └── chat.ts        # 聊天 API
├── components/        # 通用组件
│   ├── ChatMessage.vue
│   ├── ChatInput.vue
│   └── LoadingDots.vue
├── views/             # 页面
│   ├── ChatView.vue
│   └── KnowledgeBaseView.vue
├── stores/            # Pinia 状态
│   └── chatStore.ts
├── composables/       # 组合式函数
│   └── useStreamSmoother.ts
├── assets/
│   └── css/
│       └── base.css   # 全局样式变量
└── App.vue
```

### 4.3 聊天组件实现

**ChatMessage.vue（消息气泡）：**

```vue
<template>
  <div :class="['message', message.role]">
    <div class="avatar">
      {{ message.role === 'user' ? '👤' : '🤖' }}
    </div>
    <div class="content">
      <div class="text">{{ message.content }}</div>
      <div class="time">{{ formatTime(message.timestamp) }}</div>
    </div>
  </div>
</template>

<script setup>
defineProps({
  message: {
    type: Object,
    required: true
  }
})

function formatTime(timestamp) {
  return new Date(timestamp).toLocaleTimeString('zh-CN', {
    hour: '2-digit',
    minute: '2-digit'
  })
}
</script>

<style scoped>
.message {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
}
.message.user {
  flex-direction: row-reverse;
}
</style>
```

**ChatView.vue（聊天页面）：**

```vue
<template>
  <div class="chat-container">
    <div class="messages">
      <ChatMessage
        v-for="msg in messages"
        :key="msg.id"
        :message="msg"
      />
    </div>
    <ChatInput @send="handleSend" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import ChatMessage from '@/components/ChatMessage.vue'
import ChatInput from '@/components/ChatInput.vue'
import { chatApi } from '@/apis/chat'

const messages = ref([])

async function handleSend(text) {
  // 添加用户消息
  messages.value.push({
    id: Date.now(),
    role: 'user',
    content: text,
    timestamp: Date.now()
  })

  // 调用 API
  const response = await chatApi.sendMessage(text)
  messages.value.push({
    id: Date.now() + 1,
    role: 'assistant',
    content: response,
    timestamp: Date.now()
  })
}
</script>
```

### 4.4 调用后端 API

**apis/chat.ts：**

```typescript
import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 60000
})

export const chatApi = {
  sendMessage(message: string) {
    return api.post('/chat', { message })
  },

  streamMessage(message: string) {
    return api.post('/chat/stream', { message }, {
      responseType: 'stream'
    })
  }
}
```

### 4.5 前端流式响应实现

```typescript
async function* streamChat(message: string) {
  const response = await fetch('/api/chat/stream', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message })
  })

  const reader = response.body?.getReader()
  const decoder = new TextDecoder()

  while (reader) {
    const { done, value } = await reader.read()
    if (done) break
    yield decoder.decode(value)
  }
}

// 使用
for await (const chunk of streamChat('你好')) {
  console.log(chunk) // 逐字输出
}
```

### 4.6 语析前端流式方案

语析使用 `useStreamSmoother` 组合式函数统一处理：
- Agent runs SSE
- 普通聊天流
- 审批恢复流

阅读源码理解其实现：
`web/src/composables/useStreamSmoother.ts`

## 实践任务

- [ ] 创建基础的 Vue 项目（可用 `npm create vue@latest`）
- [ ] 实现 ChatMessage 组件
- [ ] 实现 ChatInput 组件
- [ ] 实现消息列表展示
- [ ] 调用后端 API 发送消息
- [ ] 实现流式响应显示

---

## 下一步

进入 [Phase 5：知识图谱集成](./Phase-05-Knowledge-Graph.md)

---

## 扩展学习

- [Vue 3 官方文档](https://vuejs.org/guide/introduction.html)
- [Pinia 状态管理](https://pinia.vuejs.org/)
- [Vue Router 路由](https://router.vuejs.org/)
