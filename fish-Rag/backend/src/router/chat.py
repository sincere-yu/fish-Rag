"""对话路由"""
import json
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from src.schema.chat import ChatRequest, ChatResponse, Message
from src.service.llm import llm_service
from src.model.conversation import conversation_manager

router = APIRouter(prefix="/chat", tags=["对话"])


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    非流式对话接口
    """
    try:
        response = await llm_service.chat(
            messages=request.messages,
            model=request.model,
            temperature=request.temperature,
        )
        return ChatResponse(
            content=response["content"],
            model=response["model"],
            usage=response.get("usage"),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/stream")
async def chat_stream(request: ChatRequest):
    """
    流式对话接口
    使用 Server-Sent Events (SSE)
    """
    async def event_generator():
        try:
            async for chunk in llm_service.stream_chat(
                messages=request.messages,
                model=request.model,
                temperature=request.temperature,
            ):
                # 发送每个 chunk
                yield f"data: {json.dumps({'content': chunk})}\n\n"

            # 发送结束信号
            yield f"data: {json.dumps({'content': '', 'done': True})}\n\n"

        except Exception as e:
            # 发送错误
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


@router.post("/session/{session_id}", response_model=ChatResponse)
async def chat_with_session(session_id: str, request: ChatRequest):
    """
    使用 session_id 的对话接口（带上下文，非流式）
    """
    conv = conversation_manager.get_session(session_id)
    if not conv:
        raise HTTPException(status_code=404, detail="会话不存在")

    try:
        # 获取带上下文的 messages
        context = conv.get_context()
        # 合并历史上下文 + 本次请求
        full_messages = [Message(**m) for m in context] + request.messages

        # 调用 LLM
        response = await llm_service.chat(
            messages=full_messages,
            model=request.model,
            temperature=request.temperature,
        )

        # 保存用户消息和助手回复到历史
        if request.messages:
            conv.add_message(request.messages[-1].role, request.messages[-1].content)
        conv.add_message("assistant", response["content"])

        return ChatResponse(
            content=response["content"],
            model=response["model"],
            usage=response.get("usage"),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/session/{session_id}/stream")
async def chat_with_session_stream(session_id: str, request: ChatRequest):
    """
    使用 session_id 的对话接口（带上下文，流式）
    """
    conv = conversation_manager.get_session(session_id)
    if not conv:
        raise HTTPException(status_code=404, detail="会话不存在")

    async def event_generator():
        try:
            # 获取带上下文的 messages
            context = conv.get_context()
            full_messages = [Message(**m) for m in context] + request.messages

            # 保存用户消息
            if request.messages:
                conv.add_message(request.messages[-1].role, request.messages[-1].content)

            # 流式调用
            full_response = ""
            async for chunk in llm_service.stream_chat(
                messages=full_messages,
                model=request.model,
                temperature=request.temperature,
            ):
                full_response += chunk
                yield f"data: {json.dumps({'content': chunk})}\n\n"

            # 保存助手回复
            conv.add_message("assistant", full_response)

            yield f"data: {json.dumps({'content': '', 'done': True})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'error': str(e)})}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )


# 会话管理路由
@router.post("/session")
async def create_session():
    """创建新会话"""
    session_id = conversation_manager.create_session()
    return {"session_id": session_id}


@router.get("/session/{session_id}")
async def get_session(session_id: str):
    """获取会话历史"""
    conv = conversation_manager.get_session(session_id)
    if not conv:
        raise HTTPException(status_code=404, detail="会话不存在")
    return {
        "session_id": session_id,
        "messages": conv.messages,
        "title": conv.messages[0]["content"][:30] if conv.messages else "新会话"
    }


@router.delete("/session/{session_id}")
async def delete_session(session_id: str):
    """删除会话"""
    conversation_manager.delete_session(session_id)
    return {"message": "会话已删除"}


@router.get("/sessions")
async def list_sessions():
    """列出所有会话（简要信息）"""
    sessions = []
    for sid, conv in conversation_manager.sessions.items():
        sessions.append({
            "session_id": sid,
            "title": conv.messages[0]["content"][:30] if conv.messages else "新会话",
            "message_count": len(conv.messages),
            "created_at": conv.created_at.isoformat(),
            "updated_at": conv.updated_at.isoformat(),
        })
    # 按更新时间倒序
    sessions.sort(key=lambda x: x["updated_at"], reverse=True)
    return {"sessions": sessions}
