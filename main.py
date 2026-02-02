import logging
import time
from src.enums.SpotType import SpotType
from src.services.ParkingLot import ParkingLot
from src.services.EntryGate import EntryGate
from src.services.ExitGate import ExitGate
from src.strategies.WeekdayPricingStrategy import WeekdayPricingStrategy
from src.strategies.PaymentProcessor import PaymentProcessor
from src.models.Vehicle import Vehicle
from src.enums.VehicleType import VehicleType
from src.models.Spot import Spot
from src.models.CompactSpot import CompactSpot
from src.models.LargeSpot import LargeSpot
from src.models.TwoWheelerSpot import TwoWheelerSpot
from src.models.CompactVehicle import CompactVehicle
from src.models.LargeVehicle import LargeVehicle
from src.models.TwoWheelerVehicle import TwoWheelerVehicle

# 1. Basic configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

def main() -> None:
    print("Starting Parking Lot Simulation...")
    
    # Setup Logic
    config = {
        SpotType.COMPACT: [1, 2],
        SpotType.LARGE: [3],
        SpotType.TWO_WHEELER: [4]
    }
    
    parking_lot = ParkingLot(config)
    
    pricing_strategy = WeekdayPricingStrategy() # Assuming a default strategy or mock
    payment_processor = PaymentProcessor() # Assuming a default processor or mock
    
    entry_gate = EntryGate(parking_lot, gate_id=1)
    exit_gate = ExitGate(parking_lot, gate_id=2, pricing_strategy=pricing_strategy, payment_processor=payment_processor)
    
    # Simulation
    vehicle = CompactVehicle("KA-01-AB-1234")
    
    # 1. Park Vehicle
    print("\n--- Parking Vehicle ---")
    ticket = entry_gate.park_vehicle(vehicle)
    
    if ticket:
        print(f"Vehicle parked successfully. Ticket ID: {ticket.id}")
        
        # Simulate time passing
        time.sleep(1)
        
        # 2. Exit Vehicle
        print("\n--- Exiting Vehicle ---")
        exit_success = exit_gate.exit_vehicle(vehicle)
        if exit_success:
            print("Vehicle exited successfully.")
        else:
            print("Vehicle failed to exit.")
            
    else:
        print("Failed to park vehicle.")

if __name__ == "__main__":
    main()
