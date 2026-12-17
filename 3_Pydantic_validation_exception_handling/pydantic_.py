from fastapi import FastAPI
from pydantic_ import BaseModel

app=FastAPI()

# Pydantic is a Python library used for data validation, parsing and serialization using type annotations.
# BaseModel is the base class used to define Pydantic data models.

class TicketCreate(BaseModel):
    title: str
    priority: str
    status: str

@app.post("/tickets")
def create_ticket(ticket: TicketCreate):
    return ticket

