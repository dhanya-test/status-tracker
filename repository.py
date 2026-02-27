class StatusRepository:
    def __init__(self):
        self._db = [] 
        self._counter = 1

    def get_all(self):
        return self._db

    def get_by_id(self, ticket_id: int):
        return next((t for t in self._db if t["id"] == ticket_id), None)

    def create(self, data: dict):
        data["id"] = self._counter
        data["status"] = "OPEN" # Default status
        self._db.append(data)
        self._counter += 1
        return data

    def update_status(self, ticket_id: int, new_status: str):
        for ticket in self._db:
            if ticket["id"] == ticket_id:
                ticket["status"] = new_status
                return ticket
        return None

ticket_repo = StatusRepository()