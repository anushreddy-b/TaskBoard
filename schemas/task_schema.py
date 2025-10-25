from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: Optional[str]
    due_date: Optional[date]
    status: Optional[str] = "pending"
    category_ids: Optional[List[str]] = []
    tag_ids: Optional[List[str]] = []


class TaskResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    due_date: Optional[date]
    status: str
    deleted: bool
    categories: List[dict] = []
    tags: List[dict] = []
