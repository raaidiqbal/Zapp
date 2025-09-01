from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float

class ItemCreate(ItemBase):
    seller_id: int

class ItemOut(ItemBase):
    id: int
    seller_id: int
    is_available: bool
    created_at: datetime

    class Config:
        orm_mode = True
