from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator
from enum import Enum

app=FastAPI()

class TicketCreate(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10, max_length=500)
    priority: str
    status: str ="open"

# Field() is used to configure field validation and metadata.

# Advanced Validation using enum
class TicketPriority(str, Enum):
    low="low"
    medium = "medium"
    high = "high"

class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class CreateTicket(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)
    priority: TicketPriority
    status: TicketStatus = TicketStatus.open

# Custom field validation using field_validator
# ticket titles should not contain only spaces.
class Create_Ticket(BaseModel):
    title: str = Field(min_length=5, max_length=100)
    description: str = Field(min_length=10)

    @field_validator("title")
    @classmethod
    def validate_title(cls, value: str)-> str:
        value = value.strip()

        if not value: 
            raise ValueError("Title cannot be empty")

        return value

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    return ticket