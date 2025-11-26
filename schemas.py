from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class AdvertisementCreate(BaseModel):
    title: str = Field(..., example="Продам велосипед")
    description: str = Field(..., example="Состояние отличное, без пробега по городу")
    price: int = Field(..., gt=0, example=15000)
    author: str = Field(..., example="Иван")

class AdvertisementRead(BaseModel):
    id: int
    title: str
    description: str
    price: int
    author: str
    created_at: datetime

    class Config:
        orm_mode = True