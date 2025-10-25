from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class IDModel(BaseModel):
    id: str


class PaginationResponse(BaseModel):
    items: list
    next_cursor: Optional[str] = None
