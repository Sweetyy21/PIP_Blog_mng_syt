from pydantic import BaseModel
from typing import Optional

# Schema for Incoming requests
class BlogCreate(BaseModel):
    title: str
    contnet: str
    
# Schema for Outgoing response

class BlogDisplay(BaseModel):
    id: int
    title:str
    content: str
    
    class Config:
        from_attributes = True