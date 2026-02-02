from abc import ABC
from src.enums.VehicleType import VehicleType


class Vehicle(ABC): 

    def __init__(self, plate_number: str, type: VehicleType):
        self.plate_number = plate_number
        self.type = type

        
