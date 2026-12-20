from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TicketCreate(BaseModel):
    customer_id: int
    category_id: int
    agent_id: Optional[int] = None
    subject: str
    status: str = "Open"


class TicketUpdate(BaseModel):
    customer_id: Optional[int] = None
    category_id: Optional[int] = None
    agent_id: Optional[int] = None
    subject: Optional[str] = None
    status: Optional[str] = None
    resolved_at: Optional[datetime] = None

class TicketResponse(BaseModel):
    ticket_id: int
    customer_id: Optional[int] = None
    category_id: Optional[int] = None
    agent_id: Optional[int] = None
    subject: Optional[str] = None
    status: Optional[str] = None
    created_at: Optional[datetime] = None
    resolved_at: Optional[datetime] = None


    class Config:
        from_attributes = True
