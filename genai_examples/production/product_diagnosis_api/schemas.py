from pydantic import BaseModel

class ProductRequest(BaseModel):
    question:str