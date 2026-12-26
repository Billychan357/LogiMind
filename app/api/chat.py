from fastapi import APIRouter,status,HTTPException
from langchain_core.messages import HumanMessage,AIMessage

from app.schemas import chat
from app.agent import agent

router = APIRouter(prefix="/agent",tags=["agent chat"])

@router.post("/",response_model=chat.ChatResponse,
             status_code=status.HTTP_201_CREATED)
def agent_chat(request:chat.ChatRequest):
    multiround_limit = 10
    history = request.history
    if len(request.history) > 20:
        history = history[-2*multiround_limit:]
    message_list = []
    for message in history:
        if message.role == "human":
            message_list.append(HumanMessage(message.content))
        else:
            message_list.append(AIMessage(message.content))
    human_msg = HumanMessage(request.message)
    message_list.append(human_msg)
    try:
        response = agent.agent.invoke({"messages": message_list})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=str(e))
    return {"response":response["messages"][-1].content}
