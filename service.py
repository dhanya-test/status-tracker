from repository import ticket_repo
from schemas import TicketCreate, StatusEnum

class StatusService:
    def create_ticket(self, ticket: TicketCreate):
        return ticket_repo.create(ticket.model_dump())

    def get_all_tickets(self):
        return ticket_repo.get_all()

    def update_ticket_status(self, ticket_id: int, new_status: StatusEnum):
        current_ticket = ticket_repo.get_by_id(ticket_id)
        if not current_ticket:
            return None
        
        # Simple Business Logic: Logic-based transitions
        curr = current_ticket["status"]
        
        if curr == StatusEnum.OPEN and new_status == StatusEnum.COMPLETED:
            raise ValueError("Cannot complete a ticket that hasn't been started!")
            
        return ticket_repo.update_status(ticket_id, new_status)

ticket_service = StatusService()