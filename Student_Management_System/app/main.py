from fastapi import FastAPI
from app.database import Base, engine
from app import models
from app.routers import students

app=FastAPI()

# Automatically create database tables
Base.metadata.create_all(bind=engine)

app.include_router(students.router)


