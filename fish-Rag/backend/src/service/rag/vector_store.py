"""Chroma 向量数据库封装"""
import chromadb
from chromadb.config import Settings
from typing import List, Optional
from src.config import CHROMA_PERSIST_DIR


class VectorStore:
    """Chroma 向量数据库封装"""

    def __init__(self, persist_dir: str = None):
        persist_dir = persist_dir or CHROMA_PERSIST_DIR
        self.client = chromadb.PersistentClient(
            path=persist_dir,
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"description": "RAG 文档向量库"}
        )

    def add(self, ids: List[str], embeddings: List[List[float]], documents: List[str], metadatas: Optional[List[dict]] = None):
        """批量添加文档向量"""
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas or [{}] * len(documents),
        )

    def search(self, query_embedding: List[float], top_k: int = 5) -> dict:
        """向量相似度检索"""
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"]
        )
        return results

    def delete(self, ids: List[str]):
        """删除指定 ID 的文档"""
        self.collection.delete(ids=ids)

    def count(self) -> int:
        """返回文档总数"""
        return self.collection.count()
