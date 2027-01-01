from fastapi import APIRouter,status,HTTPException,Request
from langchain_core.messages import HumanMessage,AIMessage

from app.schemas import chat
from app.agent import agent
from app.redis_utils import check_rate_limit

router = APIRouter(prefix="/agent",tags=["agent chat"])

@router.post("/",response_model=chat.ChatResponse,
             status_code=status.HTTP_201_CREATED)
def agent_chat(request:Request,agent_input:chat.ChatRequest):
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
    try:
        response = agent.agent.invoke({"messages": message_list})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=str(e))
    return {"response":response["messages"][-1].content}
