from pydantic import BaseModel,field_validator

class ChatHistory(BaseModel):
    role: str 
    content:str

    @field_validator('role',mode='after')
    @classmethod
    def human_or_ai(cls,role:str):
        if not role in ['human','ai']:
            raise ValueError("role must be in [human,ai]")
        return role

class ChatRequest(BaseModel):
    message: str
    history: list[ChatHistory] = []

class ChatResponse(BaseModel):
    response: str

