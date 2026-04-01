"""文档路由：上传、检索、删除"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
import shutil
from pathlib import Path

from ..service.rag.parser import DocumentParser
from ..service.rag.chunker import TextChunker
from ..service.rag.embedder import BGEEmbedder
from ..service.rag.vector_store import VectorStore

router = APIRouter(prefix="/documents", tags=["documents"])

# 依赖实例
UPLOAD_DIR = Path("./data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

chunker = TextChunker(chunk_size=500, overlap=50)
embedder = BGEEmbedder()
vector_store = VectorStore()


# ----------- Schemas -----------
class SearchRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5


class DocumentResponse(BaseModel):
    id: str
    content: str
    source: str
    chunk_index: int


class UploadResponse(BaseModel):
    id: str
    chunks: int
    message: str


class SearchResult(BaseModel):
    documents: list[DocumentResponse]
    distances: list[float]


# ----------- 路由 -----------
@router.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """上传文档 → 解析 → 分块 → 向量化 → 存储"""
    file_id = str(uuid.uuid4())
    file_path = UPLOAD_DIR / f"{file_id}_{file.filename}"

    # 保存文件
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    try:
        # 1. 解析
        text = DocumentParser.parse(str(file_path))

        # 2. 分块
        chunks = chunker.chunk_with_metadata(text, source=file.filename)

        # 3. 向量化 + 存储
        ids = [f"{file_id}_{i}" for i in range(len(chunks))]
        embeddings = embedder.embed([c["content"] for c in chunks])
        documents = [c["content"] for c in chunks]
        metadatas = [{"source": c["source"], "chunk_index": c["chunk_index"]} for c in chunks]

        vector_store.add(ids, embeddings, documents, metadatas)

        return UploadResponse(id=file_id, chunks=len(chunks), message="上传成功")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/search", response_model=SearchResult)
async def search_documents(req: SearchRequest):
    """检索最相似的文档块"""
    query_vec = embedder.embed_one(req.query)
    result = vector_store.search(query_vec, top_k=req.top_k)

    docs = []
    for i, doc in enumerate(result["documents"][0]):
        docs.append(DocumentResponse(
            id=result["ids"][0][i],
            content=doc,
            source=result["metadatas"][0][i].get("source", ""),
            chunk_index=result["metadatas"][0][i].get("chunk_index", 0),
        ))

    return SearchResult(
        documents=docs,
        distances=result["distances"][0],
    )


@router.delete("/{doc_id}")
async def delete_document(doc_id: str):
    """删除指定文档"""
    try:
        vector_store.delete(ids=[doc_id])
        return {"message": "删除成功"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
