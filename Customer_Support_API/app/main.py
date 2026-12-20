from fastapi import FastAPI
from app.routers import tickets

app = FastAPI()

app.include_router(tickets.router)

@app.get("/")
def home():
    return {"message": "Ticket Management API is running"}