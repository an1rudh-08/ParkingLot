from src.utils.ContextualLogging import ContextualLogging
from src.services.Gate import Gate
from src.enums.GateType import GateType
from src.services.ParkingLot import ParkingLot
from src.models.Vehicle import Vehicle
from src.models.Ticket import Ticket
from src.exceptions import ParkingFullException
import logging

class EntryGate(Gate): 

    base_logger = logging.getLogger(__name__)

    def __init__(self, lot : ParkingLot, gate_id : int): 
        super().__init__(lot, gate_id, GateType.ENTRY)
        self.logger = ContextualLogging(self.base_logger, {"gate_id": gate_id})

    def is_vehicle_allowed(self, vehicle: Vehicle) -> bool:
        return self.lot.is_spot_available(vehicle)
    
    def park_vehicle(self, vehicle: Vehicle) -> Ticket | None:
        self.logger.info(f"Vehicle {vehicle.plate_number} arrived at Entry Gate.")
        try: 
            ticket = self.lot.park_vehicle(vehicle) 
            if ticket:
                self.logger.info(f"Ticket issued: {ticket.id} for vehicle {vehicle.plate_number}")
            return ticket
        except ParkingFullException as e: 
            self.logger.warning(f"Parking Full: {e}")
            return None


    