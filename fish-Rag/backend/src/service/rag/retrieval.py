"""RAG 检索服务：检索 + Prompt 拼接"""
from .vector_store import VectorStore
from .embedder import BGEEmbedder
from ..llm import LLMService


RAG_SYSTEM_PROMPT = """你是一个基于知识库的问答助手。请根据以下参考文档回答用户问题。

**参考文档：**
{context}

**规则：**
1. 如果参考文档中有明确答案，请基于文档回答
2. 如果参考文档中没有相关信息，请回答"抱歉，知识库中没有找到相关信息"
3. 回答要简洁、准确
4. 适当引用参考文档的来源
"""


class RAGRetrieval:
    def __init__(self, top_k: int = 5):
        self.vector_store = VectorStore()
        self.embedder = BGEEmbedder()
        self.llm = LLMService()
        self.top_k = top_k

    def retrieve(self, query: str) -> list[dict]:
        """检索最相关的文档块"""
        query_vec = self.embedder.embed_one(query)
        results = self.vector_store.search(query_vec, top_k=self.top_k)

        docs = []
        for i, doc in enumerate(results["documents"][0] or []):
            docs.append({
                "content": doc,
                "source": results["metadatas"][0][i].get("source", ""),
                "distance": results["distances"][0][i],
            })
        return docs

    def build_prompt(self, query: str, docs: list[dict]) -> dict:
        """拼接 RAG Prompt"""
        if not docs:
            context = "（未找到相关文档）"
        else:
            context = "\n".join(
                f"[{d['source']}] {d['content']}" for d in docs
            )

        system_msg = RAG_SYSTEM_PROMPT.format(context=context)
        user_msg = (
            f"**用户问题：** {query}\n\n"
            f"**参考文档：**\n{context}\n\n"
            f"请根据参考文档回答问题："
        )
        return {"system": system_msg, "user": user_msg}
