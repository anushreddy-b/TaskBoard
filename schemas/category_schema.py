from pydantic import BaseModel, Field
from typing import Optional


class CategoryCreate(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str]


class CategoryResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
