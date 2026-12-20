from sqlalchemy import Column, Integer, String, Text, DateTime
from app.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    ticket_id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer)
    category_id = Column(Integer)
    agent_id = Column(Integer)
    subject = Column(String)
    status = Column(String)
    created_at = Column(DateTime)
    resolved_at = Column(DateTime)