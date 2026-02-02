from src.models.Vehicle import Vehicle
from src.enums.VehicleType import VehicleType


class CompactVehicle(Vehicle): 
    price_per_hour = 20

    def __init__(self, plate_number: str):
        super().__init__(plate_number, VehicleType.COMPACT)