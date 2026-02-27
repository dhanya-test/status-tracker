from fastapi import APIRouter, HTTPException
from schemas import Ticket, TicketCreate, TicketUpdate
from service import ticket_service

router = APIRouter(prefix="/tickets", tags=["Status Tracker"])

@router.post("/", response_model=Ticket)
def create(ticket: TicketCreate):
    return ticket_service.create_ticket(ticket)

@router.get("/", response_model=list[Ticket])
def list_all():
    return ticket_service.get_all_tickets()

@router.patch("/{ticket_id}", response_model=Ticket)
def update_status(ticket_id: int, update_data: TicketUpdate):
    try:
        updated = ticket_service.update_ticket_status(ticket_id, update_data.status)
        if not updated:
            raise HTTPException(status_code=404, detail="Ticket not found")
        return updated
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))