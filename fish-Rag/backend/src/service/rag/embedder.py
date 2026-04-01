"""Embedding 向量化服务，支持 BGE 和 Ollama"""
import httpx
from typing import List
from src.config import (
    EMBEDDER_TYPE, OLLAMA_API_BASE, OLLAMA_MODEL,
    BGE_API_BASE, BGE_MODEL
)


class BGEEmbedder:
    """Embedding API 客户端（BGE / Ollama 兼容 OpenAI 格式）"""

    def __init__(self, api_base: str = None, model: str = None):
        self.type = EMBEDDER_TYPE or "ollama"

        if self.type == "bge":
            self.api_base = (api_base or BGE_API_BASE).rstrip("/")
            self.model = model or BGE_MODEL
        else:  # ollama
            self.api_base = (api_base or OLLAMA_API_BASE).rstrip("/")
            self.model = model or OLLAMA_MODEL

    def embed(self, texts: List[str]) -> List[List[float]]:
        """
        调用 Embedding API 将文本列表转为向量列表
        BGE/Ollama 均兼容 OpenAI /v1/embeddings 格式
        """
        resp = httpx.post(
            f"{self.api_base}/v1/embeddings",
            json={"model": self.model, "input": texts},
            timeout=30.0,
        )
        resp.raise_for_status()
        result = resp.json()
        return [item["embedding"] for item in result["data"]]

    def embed_one(self, text: str) -> List[float]:
        """单文本嵌入"""
        return self.embed([text])[0]
