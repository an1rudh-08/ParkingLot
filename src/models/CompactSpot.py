from src.models.Spot import Spot
from src.enums.SpotType import SpotType
from src.models.Vehicle import Vehicle
from src.enums.VehicleType import VehicleType


class CompactSpot(Spot): 

    spot_type = SpotType.COMPACT

    def __init__(self, spot_number: int):
        super().__init__(spot_number)

    def assign_vehicle(self, vehicle: Vehicle): 
        if not vehicle.type == VehicleType.COMPACT:
            raise Exception("Vehicle type not compatible with Compact Spot")
        self.vehicle = vehicle
        self.is_available = False
