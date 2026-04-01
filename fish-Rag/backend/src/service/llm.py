"""LLM 服务 - 封装 OpenAI 兼容 API 调用"""
import json
import asyncio
from typing import AsyncGenerator
from openai import AsyncOpenAI
from src.config import OPENAI_API_KEY, OPENAI_API_BASE
from src.schema.chat import Message


class LLMService:
    """LLM 服务类"""

    def __init__(self):
        self.client = AsyncOpenAI(
            api_key=OPENAI_API_KEY,
            base_url=OPENAI_API_BASE,
        )

    async def chat(self, messages: list[Message], model: str, temperature: float = 0.7) -> dict:
        """
        非流式对话
        返回完整响应
        """
        response = await self.client.chat.completions.create(
            model=model,
            messages=[m.model_dump() for m in messages],
            temperature=temperature,
            stream=False,
        )

        return {
            "content": response.choices[0].message.content or "",
            "model": model,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            }
        }

    async def stream_chat(self, messages: list[Message], model: str, temperature: float = 0.7) -> AsyncGenerator[str, None]:
        """
        流式对话
        yield 每个 chunk 的 content
        """
        stream = await self.client.chat.completions.create(
            model=model,
            messages=[m.model_dump() for m in messages],
            temperature=temperature,
            stream=True,
        )

        async for chunk in stream:
            if not chunk.choices:
                continue
            delta = chunk.choices[0].delta
            if delta and delta.content:
                yield delta.content


# 全局单例
llm_service = LLMService()
