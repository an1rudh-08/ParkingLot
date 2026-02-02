import threading
import logging
from src.enums.VehicleType import VehicleType
from src.factories.SpotFactory import SpotFactory
from src.models.Spot import Spot
from src.models.Ticket import Ticket
from src.models.Vehicle import Vehicle
from src.exceptions.DuplicateEntryException import DuplicateEntryException
from src.exceptions.ParkingFullException import ParkingFullException
from src.enums.SpotType import SpotType


class ParkingLot:

    logger = logging.getLogger(__name__)

    VEHICLE_SPOT_MAPPING = {
        VehicleType.TWO_WHEELER: SpotType.TWO_WHEELER,
        VehicleType.COMPACT: SpotType.COMPACT,
        VehicleType.LARGE: SpotType.LARGE
    }
    
    def __init__(self,
        config: dict[SpotType, list[int]]

    ): 
        self.active_tickets: dict[str, Ticket] = {}  # vehicle_id -> Ticket
        self.available_spots = self.initialize_spots(config)
        self.lock = threading.RLock()

    def initialize_spots(self, config: dict[SpotType, list[int]]) -> dict[SpotType, set[Spot]]:
        available_spots = {}
        for spot_type, spot_ids in config.items():
            available_spots[spot_type] = set(SpotFactory.create_spots(spot_type, spot_ids))
        return available_spots


    def park_vehicle(self, vehicle: Vehicle) -> Ticket | None: 
        with self.lock: 
            if not self.is_spot_available(vehicle):
                raise ParkingFullException()
            if vehicle.plate_number in self.active_tickets: 
                raise DuplicateEntryException()
            spot = self.find_spot(vehicle)
            ticket = Ticket(vehicle, spot)
            self.add_ticket(ticket)
            spot.assign_vehicle(vehicle)
            self.logger.info(f"Allocated spot {spot.id} to vehicle {vehicle.plate_number}")
            return ticket
        
    
    def find_spot(self, vehicle: Vehicle) -> Spot: 
        spot_type = ParkingLot.VEHICLE_SPOT_MAPPING[vehicle.type]
        spot = self.get_available_spot(self.available_spots[spot_type])
        return spot

    def get_available_spot(self, available_spots: set[Spot]) -> Spot:
        if available_spots:
            return available_spots.pop()
        else: 
            raise Exception("No available spots of the requested type.")
        
    def is_spot_available(self, vehicle: Vehicle) -> bool:
        spot_type = ParkingLot.VEHICLE_SPOT_MAPPING[vehicle.type]
        return len(self.available_spots[spot_type]) > 0
        

    def get_ticket_by_car(self, vehicle: Vehicle):
        return self.active_tickets.get(vehicle.plate_number, None)
    
    def remove_ticket(self, vehicle: Vehicle):
        if vehicle.plate_number in self.active_tickets:
            del self.active_tickets[vehicle.plate_number]

    def add_ticket(self, ticket: Ticket):
        if ticket.vehicle.plate_number in self.active_tickets:
            raise DuplicateEntryException()
        self.active_tickets[ticket.vehicle.plate_number] = ticket



    def process_exit(self, ticket: Ticket): 
        with self.lock: 
            ticket.spot.remove_vehicle()
            # Use the spot's type to put it back in the correct pool
            self.available_spots[ticket.spot.spot_type].add(ticket.spot)
            self.remove_ticket(ticket.vehicle)
            ticket.close_ticket()
            self.logger.info(f"Freed spot {ticket.spot.id} from vehicle {ticket.vehicle.plate_number}")

    
        


    
 


    

    


    
        

