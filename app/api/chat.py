from fastapi import APIRouter,status,HTTPException
from langchain_core.messages import HumanMessage 

from app.schemas import chat
from app.agent import agent

router = APIRouter(prefix="/agent",tags=["agent chat"])

@router.post("/",response_model=chat.ChatResponse,
             status_code=status.HTTP_201_CREATED)
def agent_chat(request:chat.ChatRequest):
    human_msg = HumanMessage(request.message)
    try:
        response = agent.agent.invoke({"messages": [human_msg]})
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                            detail=str(e))
    return {"response":response["messages"][-1].content}
