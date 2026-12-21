from sqlalchemy import Column, Integer, String
from app.database import Base

class Student(Base):
    __tablename__="students"

    id=Column(Integer,primary_key=True, index=True)
    name=Column(String, index=True, nullable=False)
    email=Column(String, index=True, unique=True, nullable=False)
    age=Column(Integer, index=True, nullable=False)
    course=Column(String, index=True, nullable=False)
