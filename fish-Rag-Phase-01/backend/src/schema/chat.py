"""对话相关的数据模型"""
from pydantic import BaseModel, Field
from typing import List, Optional


class Message(BaseModel):
    """单条消息"""
    role: str = Field(..., description="角色: user/assistant/system")
    content: str = Field(..., description="消息内容")


class ChatRequest(BaseModel):
    """对话请求"""
    messages: List[Message] = Field(..., description="对话历史")
    model: str = Field(default="DeepSeek-R1-0528-Qwen3-8B", description="模型名称")
    temperature: float = Field(default=0.7, ge=0, le=2)
    stream: bool = Field(default=False, description="是否流式输出")


class ChatResponse(BaseModel):
    """对话响应"""
    content: Optional[str] = ""
    model: str
    usage: Optional[dict] = None


class StreamChunk(BaseModel):
    """流式输出块"""
    content: str
    done: bool = False
