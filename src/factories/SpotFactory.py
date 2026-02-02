from src.enums.SpotType import SpotType
from src.models.Spot import Spot
from src.models.CompactSpot import CompactSpot
from src.models.LargeSpot import LargeSpot
from src.models.TwoWheelerSpot import TwoWheelerSpot


class SpotFactory:
    @staticmethod
    def create_spot(spot_type: SpotType, spot_number: int) -> Spot:
        return Spot.spot_registry[spot_type](spot_number)

    @staticmethod
    def create_spots(spot_type: SpotType, ids: list[int]) -> list[Spot]:
        return [SpotFactory.create_spot(spot_type, i) for i in ids]

    