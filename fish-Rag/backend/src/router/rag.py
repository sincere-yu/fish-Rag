"""RAG 问答路由"""
import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional

from ..service.rag.retrieval import RAGRetrieval
from ..schema.chat import Message

router = APIRouter(prefix="/rag", tags=["rag"])
rag_service = RAGRetrieval(top_k=5)


class RAGRequest(BaseModel):
    query: str
    stream: Optional[bool] = True


@router.post("/chat")
async def rag_chat(req: RAGRequest):
    """RAG 流式问答"""
    # 1. 检索相关文档
    docs = rag_service.retrieve(req.query)

    # 2. 构建 Prompt
    prompt = rag_service.build_prompt(req.query, docs)

    # 3. 调用 LLM 流式生成
    async def generate():
        try:
            async for chunk in rag_service.llm.stream_chat(
                messages=[
                    Message(role="system", content=prompt["system"]),
                    Message(role="user", content=prompt["user"]),
                ],
                model="DeepSeek-R1-0528-Qwen3-8B",
            ):
                yield f"data: {json.dumps({'content': chunk})}\n\n"

            yield f"data: {json.dumps({'content': '', 'done': True})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
