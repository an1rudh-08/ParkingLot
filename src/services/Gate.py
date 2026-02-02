from abc import ABC
from src.enums.GateType import GateType
from src.services.ParkingLot import ParkingLot


class Gate(ABC): 

    def __init__(self, lot : ParkingLot, gate_id : int, gate_type : GateType): 
        self.lot = lot 
        self.gate_id = gate_id
        self.gate_type = gate_type