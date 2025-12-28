from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.domain.models import Status


class TaskIn(BaseModel):
    title: str = Field(..., max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    status: Optional[Status] = None
    due_date: Optional[datetime] = None


class TaskOut(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    status: Optional[Status] = None
    due_date: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
