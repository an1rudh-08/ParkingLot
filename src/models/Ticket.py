from src.models.Vehicle import Vehicle
from src.models.Spot import Spot
from datetime import datetime

import uuid

class Ticket: 
    def __init__(self, vehicle: Vehicle, spot: Spot):
        self.id = str(uuid.uuid4())
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = datetime.now()
        self.exit_time: datetime | None = None  # Add type annotation
        self._payable_amount = 0.0 # Renamed to snake_case, kept as internal for property
        self.is_paid = False
        self.status = True

    @property
    def payable_amount(self):
        return self._payable_amount

    @payable_amount.setter
    def payable_amount(self, amount: float):
        self._payable_amount = amount
    
    def mark_exit(self, exit_time: datetime): 
        self.exit_time = exit_time

    
    def close_ticket(self):
        self.status = False

        