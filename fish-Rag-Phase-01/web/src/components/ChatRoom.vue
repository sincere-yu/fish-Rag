<script setup>
import { ref, reactive, nextTick, computed, onMounted } from 'vue'
import {
  chat, streamChat,
  createSession, deleteSession,
  chatWithSession, streamChatWithSession,
  getSession, listSessions
} from '../api/chat.js'

// ============================================
// 会话列表（来自后端）
// ============================================
const sessions = reactive([])
const currentSessionId = ref(null)
const messages = reactive([])
const input = ref('')
const isStreaming = ref(false)
const messagesContainer = ref(null)

// 无会话时的本地模式
const localStreamMode = ref(true)
const localSessionMode = ref(false)  // 普通模式：不带上下文

// 获取当前会话对象
const currentSession = computed(() => sessions.find(s => s.id === currentSessionId.value))

// 当前启用的流式模式（优先用会话的设置，否则用本地默认）
const activeStreamMode = computed(() => currentSession.value?.streamMode ?? localStreamMode.value)

// 当前启用的上下文模式（优先用会话的设置，否则用本地默认）
// 会话模式 = 带上下文（使用后端 session 存储历史）
// 普通模式 = 不带上下文（每个请求独立，无记忆）
const activeSessionMode = computed(() => currentSession.value?.sessionMode ?? localSessionMode.value)

// ============================================
// 生命周期
// ============================================
onMounted(async () => {
  // 启动时：从后端拉取所有会话列表
  try {
    const data = await listSessions()
    sessions.push(...data.sessions.map(s => ({
      id: s.session_id,
      title: s.title,
      streamMode: true,    // 新会话默认流式
      messages: []
    })))
  } catch (e) {
    console.error('加载会话列表失败:', e)
  }
})

// ============================================
// 滚动到底部
// ============================================
function scrollToBottom() {
  nextTick(() => {
    if (messagesContainer.value) {
      messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
    }
  })
}

// ============================================
// 发送消息
// ============================================
async function sendMessage() {
  if (!input.value.trim() || isStreaming.value) return

  const userMsg = { role: 'user', content: input.value }
  messages.push(userMsg)
  input.value = ''
  isStreaming.value = true
  scrollToBottom()

  try {
    // assistant 消息必须用 reactive，这样 content 变化才触发视图更新
    const assistantMsg = reactive({ role: 'assistant', content: '' })
    messages.push(assistantMsg)

    // 根据上下文模式选择 endpoint
    // 会话模式：带上下文，后端自己维护历史，前端只发当前用户消息
    // 普通模式：每个请求独立，前端累积所有消息一起发
    if (activeSessionMode.value && currentSessionId.value) {
      // 会话模式 - 只发当前用户消息，后端负责追加上下文
      const userOnlyMsg = [{ role: 'user', content: userMsg.content }]
      if (activeStreamMode.value) {
        await streamChatWithSession(currentSessionId.value, userOnlyMsg, undefined, {
          onChunk: (chunk) => {
            assistantMsg.content += chunk
            scrollToBottom()
          }
        })
      } else {
        const result = await chatWithSession(currentSessionId.value, userOnlyMsg)
        assistantMsg.content = result.content
      }
    } else {
      // 普通模式 - 带上一次对话的历史（前端累积），不带服务端 session
      const apiMessages = messages
        .filter(m => m.role === 'user' || (m.role === 'assistant' && m.content))
        .map(m => ({ role: m.role, content: m.content }))
      if (activeStreamMode.value) {
        await streamChat(apiMessages, undefined, {
          onChunk: (chunk) => {
            assistantMsg.content += chunk
            scrollToBottom()
          }
        })
      } else {
        const result = await chat(apiMessages)
        assistantMsg.content = result.content
      }
    }

    // 更新会话标题（用第一条用户消息）
    if (currentSession.value && !currentSession.value.title) {
      currentSession.value.title = userMsg.content.slice(0, 30) + (userMsg.content.length > 30 ? '...' : '')
    }

  } catch (error) {
    messages.push({ role: 'assistant', content: `错误: ${error.message}` })
  } finally {
    isStreaming.value = false
    scrollToBottom()
  }
}

// ============================================
// 新建会话（同时在后端创建）
// ============================================
async function startSession() {
  try {
    const result = await createSession()
    const newSession = {
      id: result.session_id,
      title: '',
      streamMode: true,    // 默认流式
      sessionMode: false,  // 默认普通（不带上下文）
      messages: []
    }
    sessions.unshift(newSession)
    switchSession(newSession.id)
  } catch (error) {
    console.error('创建会话失败:', error)
  }
}

// ============================================
// 切换会话
// ============================================
async function switchSession(sessionId) {
  const session = sessions.find(s => s.id === sessionId)
  if (!session) return

  currentSessionId.value = sessionId
  messages.length = 0

  // 从后端获取该会话的历史消息
  try {
    const data = await getSession(sessionId)
    if (data.messages && data.messages.length > 0) {
      // 转换为 reactive 对象以支持实时更新
      for (const msg of data.messages) {
        messages.push(reactive(msg))
      }
    }
    if (data.title && data.title !== '新会话') {
      session.title = data.title
    }
  } catch (e) {
    console.error('获取会话历史失败:', e)
  }

  scrollToBottom()
}

// ============================================
// 删除会话
// ============================================
async function deleteSessionItem(sessionId, event) {
  event.stopPropagation()
  if (sessionId === currentSessionId.value) {
    messages.length = 0
    currentSessionId.value = null
  }
  try {
    await deleteSession(sessionId)
  } catch (e) {
    console.error('删除会话失败:', e)
  }
  const idx = sessions.findIndex(s => s.id === sessionId)
  if (idx !== -1) sessions.splice(idx, 1)
}

// ============================================
// 切换流式/普通模式（仅影响当前会话）
// ============================================
function toggleStreamMode() {
  if (currentSession.value) {
    currentSession.value.streamMode = !currentSession.value.streamMode
  } else {
    localStreamMode.value = !localStreamMode.value
  }
}

// ============================================
// 切换上下文模式（会话/普通）
// 会话 = 带上下文（使用后端 session）；普通 = 不带上下文
// ============================================
function toggleSessionMode() {
  if (currentSession.value) {
    currentSession.value.sessionMode = !currentSession.value.sessionMode
  } else {
    localSessionMode.value = !localSessionMode.value
  }
}

// ============================================
// 格式化时间
// ============================================
function formatTime(date) {
  return new Date(date).toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
}
</script>

<template>
  <div class="chat-wrapper">
    <!-- ============================================ -->
    <!-- 侧边栏 -->
    <!-- ============================================ -->
    <aside class="sidebar">
      <div class="sidebar-header">
        <h3>Fish-RAG</h3>
        <button class="new-chat-btn" @click="startSession">+ 新会话</button>
      </div>

      <!-- 会话列表 -->
      <div class="session-list">
        <div
          v-for="session in sessions"
          :key="session.id"
          :class="['session-item', { active: session.id === currentSessionId }]"
          @click="switchSession(session.id)"
        >
          <div class="session-info">
            <span class="session-title">{{ session.title || '新会话' }}</span>
            <div class="session-modes">
              <span :class="['mode-tag', session.sessionMode ? 'active' : '']">
                {{ session.sessionMode ? '会话' : '普通' }}
              </span>
              <span :class="['mode-tag', session.streamMode ? 'active' : '']">
                {{ session.streamMode ? '流式' : '普通' }}
              </span>
            </div>
          </div>
          <button class="delete-btn" @click="deleteSessionItem(session.id, $event)">×</button>
        </div>

        <div v-if="sessions.length === 0" class="empty-sessions">
          暂无会话记录
        </div>
      </div>
    </aside>

    <!-- ============================================ -->
    <!-- 主聊天区 -->
    <!-- ============================================ -->
    <main class="chat-main">
      <!-- 工具栏 -->
      <div class="toolbar">
        <div class="toolbar-title">
          {{ currentSession ? (currentSession.title || '新会话') : '普通对话' }}
        </div>
        <div class="toolbar-actions">
          <!-- 上下文模式：会话（带上下文）/ 普通（不带上下文）-->
          <button
            :class="['tool-btn', { active: activeSessionMode }]"
            @click="toggleSessionMode"
            title="会话模式：带上下文；普通模式：独立请求"
          >
            {{ activeSessionMode ? '🔗 会话' : '🔓 普通' }}
          </button>
          <!-- 输出模式：流式 / 普通 -->
          <button
            :class="['tool-btn', { active: activeStreamMode }]"
            @click="toggleStreamMode"
            title="流式输出：逐字显示；普通输出：一次性显示"
          >
            {{ activeStreamMode ? '🌊 流式' : '📄 普通' }}
          </button>
        </div>
      </div>

      <!-- 消息列表 -->
      <div class="messages-container" ref="messagesContainer">
        <div v-if="messages.length === 0" class="empty-state">
          <div class="empty-icon">💬</div>
          <p>{{ currentSession ? '开始对话吧' : '选择一个会话或创建新会话' }}</p>
          <span>
            {{ activeSessionMode ? '🔗 会话上下文' : '🔓 独立请求' }} +
            {{ activeStreamMode ? '🌊 流式输出' : '📄 普通输出' }}
          </span>
        </div>

        <div
          v-for="(msg, idx) in messages"
          :key="idx"
          :class="['message', msg.role]"
        >
          <div class="avatar">{{ msg.role === 'user' ? '👤' : '🤖' }}</div>
          <div class="message-body">
            <div class="message-content">{{ msg.content }}</div>
          </div>
        </div>
      </div>

      <!-- 输入区 -->
      <div class="input-area">
        <input
          v-model="input"
          @keyup.enter="sendMessage"
          placeholder="输入消息..."
          :disabled="isStreaming"
          class="input-field"
        />
        <button
          @click="sendMessage"
          :disabled="isStreaming || !input.trim()"
          class="send-btn"
        >
          {{ isStreaming ? '发送中...' : '发送' }}
        </button>
      </div>
    </main>
  </div>
</template>

<style scoped>
.chat-wrapper {
  display: flex;
  height: 100vh;
  background: #1a1a2e;
  color: #eee;
}

/* 侧边栏 */
.sidebar {
  width: 280px;
  background: #16213e;
  border-right: 1px solid #2a2a4a;
  display: flex;
  flex-direction: column;
}

.sidebar-header {
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.sidebar-header h3 {
  margin: 0;
  font-size: 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.new-chat-btn {
  width: 100%;
  padding: 12px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 14px;
  transition: background 0.2s;
}

.new-chat-btn:hover {
  background: #5a6fd6;
}

/* 会话列表 */
.session-list {
  flex: 1;
  overflow-y: auto;
  padding: 15px 10px;
}

.session-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 14px;
  margin-bottom: 4px;
  border-radius: 8px;
  cursor: pointer;
  transition: background 0.2s;
}

.session-item:hover {
  background: #1a1a2e;
}

.session-item.active {
  background: #2a2a4a;
}

.session-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
  overflow: hidden;
}

.session-title {
  font-size: 14px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.session-modes {
  display: flex;
  gap: 4px;
}

.mode-tag {
  font-size: 10px;
  padding: 2px 6px;
  border-radius: 4px;
  background: #3a3a5a;
  color: #888;
}

.mode-tag.active {
  background: #667eea33;
  color: #667eea;
}

.delete-btn {
  background: transparent;
  border: none;
  color: #666;
  font-size: 18px;
  cursor: pointer;
  padding: 4px 8px;
  opacity: 0;
  transition: all 0.2s;
}

.session-item:hover .delete-btn {
  opacity: 1;
}

.delete-btn:hover {
  color: #e74c3c;
}

.empty-sessions {
  text-align: center;
  color: #666;
  font-size: 13px;
  padding: 30px 0;
}

/* 主聊天区 */
.chat-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  max-width: 900px;
  margin: 0 auto;
  width: 100%;
}

/* 工具栏 */
.toolbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 20px;
  background: #16213e;
  border-bottom: 1px solid #2a2a4a;
}

.toolbar-title {
  font-size: 14px;
  color: #888;
}

.toolbar-actions {
  display: flex;
  gap: 10px;
}

.tool-btn {
  padding: 6px 12px;
  background: #2a2a4a;
  border: none;
  border-radius: 6px;
  color: #888;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.2s;
}

.tool-btn:hover {
  background: #3a3a5a;
}

.tool-btn.active {
  background: #667eea;
  color: white;
}

/* 消息列表 */
.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 30px 20px;
}

.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  color: #888;
}

.empty-icon {
  font-size: 64px;
  margin-bottom: 20px;
}

.empty-state p {
  margin: 0 0 8px;
  font-size: 20px;
  color: #eee;
}

.empty-state span {
  font-size: 14px;
}

/* 消息 */
.message {
  display: flex;
  gap: 15px;
  margin-bottom: 25px;
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.message.user {
  flex-direction: row-reverse;
}

.avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background: #2a2a4a;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  flex-shrink: 0;
}

.message.user .avatar {
  background: #667eea;
}

.message-body {
  max-width: 70%;
}

.message-content {
  padding: 12px 16px;
  border-radius: 16px;
  line-height: 1.6;
  white-space: pre-wrap;
  word-break: break-word;
}

.message.user .message-content {
  background: #667eea;
  border-bottom-right-radius: 4px;
}

.message.assistant .message-content {
  background: #2a2a4a;
  border-bottom-left-radius: 4px;
}

/* 输入区 */
.input-area {
  display: flex;
  gap: 12px;
  padding: 20px;
  background: #16213e;
  border-top: 1px solid #2a2a4a;
}

.input-field {
  flex: 1;
  padding: 14px 18px;
  background: #1a1a2e;
  border: 1px solid #2a2a4a;
  border-radius: 25px;
  color: #eee;
  font-size: 15px;
  outline: none;
  transition: border-color 0.2s;
}

.input-field:focus {
  border-color: #667eea;
}

.input-field::placeholder {
  color: #666;
}

.input-field:disabled {
  opacity: 0.5;
}

.send-btn {
  padding: 14px 28px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 25px;
  cursor: pointer;
  font-size: 15px;
  font-weight: 500;
  transition: all 0.2s;
}

.send-btn:hover:not(:disabled) {
  background: #5a6fd6;
  transform: translateY(-1px);
}

.send-btn:disabled {
  background: #3a3a5a;
  cursor: not-allowed;
}
</style>
