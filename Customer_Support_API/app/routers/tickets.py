from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.dependencies import get_db
from app.models import Ticket
from app.schemas import TicketCreate, TicketResponse, TicketUpdate
from datetime import datetime

router = APIRouter(prefix="/tickets", tags=["Tickets"])

@router.get("/summary")
def get_ticket_summary(db: Session = Depends(get_db)):

    total = db.query(Ticket).count()

    open_tickets = db.query(Ticket).filter(
        Ticket.status == "open"
    ).count()

    resolved = db.query(Ticket).filter(
        Ticket.status == "resolved"
    ).count()

    return {
        "total_tickets": total,
        "open_tickets": open_tickets,
        "resolved_tickets": resolved
    }

@router.get("/health")
def health_check(db: Session = Depends(get_db)):

    try:
        db.execute(text("SELECT 1"))

        return {
            "status": "healthy",
            "database": "connected"
        }

    except Exception:
        return {
            "status": "unhealthy",
            "database": "disconnected"
        }


@router.post("/", response_model=TicketResponse, status_code=201)
def create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):

    new_ticket = Ticket(
        customer_id=ticket.customer_id,
        category_id=ticket.category_id,
        agent_id=ticket.agent_id,
        subject=ticket.subject,
        status=ticket.status,
        created_at=datetime.now(),
        resolved_at=None
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket

@router.get("/", response_model=list[TicketResponse])
def get_tickets(db: Session = Depends(get_db)):

    tickets = db.query(Ticket).all()

    return tickets

@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    return ticket

@router.patch("/{ticket_id}", response_model=TicketResponse)
def update_ticket(
    ticket_id: int,
    ticket_data: TicketUpdate,
    db: Session = Depends(get_db)
):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    update_data = ticket_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(ticket, key, value)

    db.commit()
    db.refresh(ticket)

    return ticket


@router.delete("/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):

    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()

    if ticket is None:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    db.delete(ticket)
    db.commit()

    return None


@router.get("/summary")
def get_ticket_summary(db: Session = Depends(get_db)):

    total = db.query(Ticket).count()

    open_tickets = db.query(Ticket).filter(
        Ticket.status == "open"
    ).count()

    resolved = db.query(Ticket).filter(
        Ticket.status == "resolved"
    ).count()

    return {
        "total_tickets": total,
        "open_tickets": open_tickets,
        "resolved_tickets": resolved
    }
