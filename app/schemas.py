from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class AdCreate(BaseModel):
    title: str
    description: str
    price: float = Field(gt=0)
    author: str


class AdUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    author: Optional[str] = None


class AdResponse(BaseModel):
    id: int
    title: str
    description: str
    price: float
    author: str
    created_at: datetime

    class Config:
        from_attributes = True
