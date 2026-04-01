/**
 * ============================================
 * API 封装 - 参考 Yuxi 项目 SSE 流式处理模式
 * ============================================
 *
 * 核心设计：采用 callback-based 模式处理 SSE (Server-Sent Events) 流，
 * 区别于 async generator 模式，这种方式能更可靠地在每个数据块到达时
 * 立即触发回调，实现真正的实时流式渲染。
 *
 * 为什么不用 async generator？
 * async generator 在 for await...of 循环中每次 iteration 之间有
 * await 间隙，如果数据到达很快或者 event loop 被阻塞，回调不会立即执行。
 * 而 callback 模式在数据解析完成后立即调用 onChunk，没有额外等待。
 */

// API Base - 使用 Vite 代理（开发环境转发到 FastAPI 后端）
const API_BASE = ''

/**
 * ============================================
 * SSE 流处理器 - 核心通用函数
 * ============================================
 *
 * 职责：解析 SSE 格式的响应流，逐条提取 data 事件并触发回调。
 *
 * SSE 格式说明：
 *   每个数据包以换行符分隔，格式如：
 *   data: {"content": "你好"}
 *   data: {"content": "，"}
 *   data: {"content": "今天"}
 *   data: {"done": true}
 *
 * @param {Response} response - fetch 返回的 Response 对象（必须已经 resolve）
 * @param {Object} callbacks - 回调函数集合
 * @param {Function} callbacks.onChunk - 收到内容片段时的回调，签名 (content: string) => void
 * @param {Function} callbacks.onDone - 流结束时的回调，签名 () => void
 * @param {Function} callbacks.onError - 出错时的回调，签名 (error: Error) => void
 *
 * 处理流程：
 *   1. 获取 response.body 的 reader
 *   2. 循环读取数据块（Uint8Array）
 *   3. 用 TextDecoder 解码（stream: true 表示保留未完成的字符）
 *   4. 按 '\n' 分割行
 *   5. 处理每行 "data: " 前缀，解析 JSON
 *   6. 根据数据结构调用对应回调
 *   7. 最后一个不完整的行留在 buffer 中，等待下次读取合并
 */
async function processSseStream(response, { onChunk, onDone, onError }) {
  // 防御检查：response 必须存在且有 body（流式响应的 body 是 ReadableStream）
  if (!response || !response.body) {
    onError?.(new Error('Invalid response: no body'))
    return
  }

  // 获取流的读取器
  const reader = response.body.getReader()
  // TextDecoder 将 Uint8Array -> 字符串
  const decoder = new TextDecoder()
  // buffer 暂存不完整的行（UTF-8 可能在字符中间被截断）
  let buffer = ''

  try {
    // 持续读取直到流结束（done: true）
    while (true) {
      const { done, value } = await reader.read()

      if (done) {
        // 流结束时如果 buffer 还有数据，尝试处理（理论上此时 buffer 应为空）
        break
      }

      // 【关键】stream: true 表示 "这是中间数据，不是最终结果"
      // 好处：TextDecoder 会保留一个字符等待下一个数据块组成完整字符
      // 例如 emoji "😀" 占 4 字节，如果只收到 2 字节就切断，
      // stream: true 会在下次 decode 时继续处理剩余字节
      buffer += decoder.decode(value, { stream: true })

      // 按换行符分割成多行
      const lines = buffer.split('\n')

      // 【关键】lines.pop() 取出最后一行
      // 最后一行可能是"不完整的"（还没收到完整的行尾），需要留在 buffer 中
      // 下次读取新数据时，这条不完整的行会和新数据拼接起来
      buffer = lines.pop() || ''

      // 遍历每行数据
      for (const rawLine of lines) {
        // 去除行尾的 \r（有些 SSE 实现用 \r\n 换行）
        const line = rawLine.replace(/\r$/, '')
        if (!line) continue // 跳过空行

        // SSE 数据行以 "data: " 开头
        if (line.startsWith('data: ')) {
          // 取出 "data: " 后面的内容
          const dataText = line.slice(6).trim()
          if (!dataText) continue // 跳过空的 data

          try {
            // 解析 JSON
            const data = JSON.parse(dataText)

            // 错误信号
            if (data.error) {
              onError?.(new Error(data.error))
              return
            }

            // 结束信号
            if (data.done) {
              onDone?.()
              return
            }

            // 内容片段 —— 这里是真正的"实时"输出点
            // 每个 data.content 到达时立即触发 onChunk
            if (data.content) {
              onChunk(data.content)
            }
          } catch (e) {
            // JSON 解析失败（如收到不完整的 JSON），只警告不中断流
            console.warn('Failed to parse SSE data:', e, dataText)
          }
        }
      }
    }
  } finally {
    // 确保释放 reader 的锁，防止内存泄漏
    try {
      reader.releaseLock()
    } catch {
      // ignore
    }
  }
}

/**
 * ============================================
 * 非流式对话
 * ============================================
 *
 * 一次性发送请求，等待完整响应返回。
 * 适用于较快的查询或不支持流式的场景。
 */
export async function chat(messages, model = 'DeepSeek-R1-0528-Qwen3-8B') {
  const response = await fetch(`${API_BASE}/chat/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ messages, model, stream: false })
  })
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * ============================================
 * 流式对话
 * ============================================
 *
 * 使用 SSE 逐块接收 LLM 的响应，每个块到达时立即通过 onChunk 回调。
 *
 * @param {Array} messages - 消息列表 [{role: "user", content: "..."}]
 * @param {string} model - 模型名称
 * @param {Object} callbacks - { onChunk, onDone, onError }
 * @returns {Promise} - resolve 表示流结束（正常或错误），reject 表示网络错误
 */
export async function streamChat(messages, model = 'DeepSeek-R1-0528-Qwen3-8B', { onChunk, onDone, onError } = {}) {
  // 发起 fetch 请求
  const response = await fetch(`${API_BASE}/chat/stream`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ messages, model, stream: true })
  })

  // 检查 HTTP 状态码
  if (!response.ok) throw new Error(await response.text())

  // 将 Response 对象交给 processSseStream 处理
  return processSseStream(response, { onChunk, onDone, onError })
}

/**
 * 创建新会话
 * 返回 { session_id: "xxx" }
 */
export async function createSession() {
  const response = await fetch(`${API_BASE}/chat/session`, {
    method: 'POST'
  })
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * 带会话的对话（非流式）
 * 会话模式会在后端保存上下文历史
 */
export async function chatWithSession(sessionId, messages, model = 'DeepSeek-R1-0528-Qwen3-8B') {
  const response = await fetch(`${API_BASE}/chat/session/${sessionId}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ messages, model, stream: false })
  })
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * 删除会话
 */
export async function deleteSession(sessionId) {
  const response = await fetch(`${API_BASE}/chat/session/${sessionId}`, {
    method: 'DELETE'
  })
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * 获取会话历史
 * 返回 { session_id, messages: [...], title: "..." }
 */
export async function getSession(sessionId) {
  const response = await fetch(`${API_BASE}/chat/session/${sessionId}`)
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * 获取所有会话列表
 * 返回 { sessions: [{ session_id, title, message_count, created_at, updated_at }] }
 */
export async function listSessions() {
  const response = await fetch(`${API_BASE}/chat/sessions`)
  if (!response.ok) throw new Error(await response.text())
  return response.json()
}

/**
 * 带会话的对话（流式）
 *
 * 与 streamChat 的区别：
 * - 请求发到 /chat/session/{sessionId}/stream
 * - 后端会自动追加会话历史到 messages 中
 * - sessionId 决定使用哪个会话的上下文
 */
export async function streamChatWithSession(sessionId, messages, model = 'DeepSeek-R1-0528-Qwen3-8B', { onChunk, onDone, onError } = {}) {
  const response = await fetch(`${API_BASE}/chat/session/${sessionId}/stream`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ messages, model, stream: true })
  })
  if (!response.ok) throw new Error(await response.text())
  return processSseStream(response, { onChunk, onDone, onError })
}
