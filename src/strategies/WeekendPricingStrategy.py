from src.strategies.PricingStrategy import PricingStrategy
from src.enums.VehicleType import VehicleType


class WeekendPricingStrategy(PricingStrategy):

    def __init__(self):
        self.rate_card = {
            VehicleType.COMPACT: 25.0,
            VehicleType.LARGE: 35.0,
            VehicleType.TWO_WHEELER: 15.0
        }

    def calculate_price(self, ticket) -> float:
        delta = ticket.exit_time - ticket.entry_time
        hours = delta.total_seconds() / 3600
        return hours * self.rate_card[ticket.vehicle.type]
