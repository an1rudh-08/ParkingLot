from abc import ABC, abstractmethod
from src.models.Vehicle import Vehicle
from src.enums.SpotType import SpotType
from typing import ClassVar

class Spot(ABC):
    spot_registry = {}
    spot_type: ClassVar[SpotType]

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if hasattr(cls, 'spot_type'):
            Spot.spot_registry[cls.spot_type] = cls

    
    def __init__(self, spot_id: int):
        self.id = spot_id
        self.vehicle = None
        self.is_available = True

    @abstractmethod
    def assign_vehicle(self, vehicle : Vehicle):
        pass

    def remove_vehicle(self):
        self.vehicle = None
        self.is_available = True
