from pydantic import BaseModel,ConfigDict

class ProductCreate(BaseModel):
    sku:str
    name:str
    category:str
    safety_stock:int

class ProductResponse(BaseModel):
    model_config=ConfigDict(from_attributes=True)

    id:int
    sku:str
    name:str
    category:str
    safety_stock:int