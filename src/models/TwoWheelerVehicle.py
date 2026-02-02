from src.models.Vehicle import Vehicle
from src.enums.VehicleType import VehicleType



class TwoWheelerVehicle(Vehicle): 
    
    def __init__(self, plate_number: str):
        super().__init__(plate_number, VehicleType.TWO_WHEELER)

        