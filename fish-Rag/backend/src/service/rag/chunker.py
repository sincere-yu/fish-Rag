"""文本分块器，将长文本切分成小的 chunk"""
from typing import List


class TextChunker:
    """固定长度分块器（按字符数）"""

    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        """
        Args:
            chunk_size: 每块最大字符数
            overlap: 块间重叠字符数（保持上下文连续）
        """
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str) -> List[str]:
        """将长文本切分成多个 chunk"""
        if not text or not text.strip():
            return []

        chunks = []
        start = 0
        text_len = len(text)

        while start < text_len:
            end = start + self.chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += self.chunk_size - self.overlap

        return chunks

    def chunk_with_metadata(self, text: str, source: str = "") -> List[dict]:
        """返回带元数据的 chunk，方便后续关联来源"""
        raw_chunks = self.chunk(text)
        return [
            {
                "content": chunk,
                "source": source,
                "chunk_index": i,
            }
            for i, chunk in enumerate(raw_chunks)
        ]
