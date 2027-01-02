from fastapi import APIRouter,status,HTTPException,Request
from langchain_core.messages import HumanMessage,AIMessage,AIMessageChunk
from fastapi.responses import StreamingResponse

from app.schemas import chat
from app.agent.agent import agent
from app.redis_utils import check_rate_limit

router = APIRouter(prefix="/agent",tags=["agent chat"])

@router.post("/",status_code=status.HTTP_201_CREATED)
async def agent_chat(request:Request,agent_input:chat.ChatRequest):
    client_ip = request.headers.get("x-client-ip") or request.client.host
    if check_rate_limit(client_ip):
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                            detail="今日额度已经用完了,请明天再来")
    
    multiround_limit = 10
    history = agent_input.history
    if len(agent_input.history) > 20:
        history = history[-2*multiround_limit:]
    message_list = []
    for message in history:
        if message.role == "human":
            message_list.append(HumanMessage(message.content))
        else:
            message_list.append(AIMessage(message.content))
    human_msg = HumanMessage(agent_input.message)
    message_list.append(human_msg)

    async def stream_output():
        async for chunk in agent.astream({"messages":message_list},stream_mode="messages",version="v2"):
            if chunk["type"] == "messages":
                msg,_ = chunk["data"]
                if not isinstance(msg,AIMessageChunk):
                    continue
                yield msg.content
    
    return StreamingResponse(stream_output(),media_type="text/event-stream",status_code=201)


 