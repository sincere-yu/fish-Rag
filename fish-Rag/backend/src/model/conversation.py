"""对话上下文管理"""
import uuid
from datetime import datetime
from typing import List, Optional
from src.schema.chat import Message


class Conversation:
    """单个对话会话"""

    def __init__(self, session_id: Optional[str] = None):
        self.session_id = session_id or str(uuid.uuid4())
        self.messages: List[dict] = []
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def add_message(self, role: str, content: str):
        """添加一条消息"""
        self.messages.append({"role": role, "content": content})
        self.updated_at = datetime.now()

    def get_context(self, max_turns: int = 10) -> List[dict]:
        """
        获取最近 N 轮对话
        每轮 = user + assistant
        """
        # 简单策略：直接返回最后 max_turns*2 条（留有余量）
        return self.messages[-max_turns * 2:]

    def clear(self):
        """清空对话历史"""
        self.messages = []
        self.updated_at = datetime.now()


class ConversationManager:
    """对话会话管理器（内存版，生产环境用 Redis）"""

    def __init__(self):
        self.sessions: dict[str, Conversation] = {}

    def create_session(self) -> str:
        """创建新会话"""
        conv = Conversation()
        self.sessions[conv.session_id] = conv
        return conv.session_id

    def get_session(self, session_id: str) -> Optional[Conversation]:
        """获取会话"""
        return self.sessions.get(session_id)

    def delete_session(self, session_id: str):
        """删除会话"""
        if session_id in self.sessions:
            del self.sessions[session_id]

    def list_sessions(self) -> List[str]:
        """列出所有会话 ID"""
        return list(self.sessions.keys())


# 全局单例
conversation_manager = ConversationManager()
