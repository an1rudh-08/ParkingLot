from src.models.Spot import Spot
from src.enums.VehicleType import VehicleType
from src.models.Vehicle import Vehicle
from src.enums.SpotType import SpotType


class TwoWheelerSpot(Spot): 
    
    spot_type = SpotType.TWO_WHEELER

    def __init__(self, spot_number: int):
        super().__init__(spot_number)


    def assign_vehicle(self, vehicle: Vehicle): 
        if vehicle.type != VehicleType.TWO_WHEELER:
            raise Exception("Vehicle type not compatible with Two-Wheeler Spot")
        self.vehicle = vehicle
        self.is_available = False

        