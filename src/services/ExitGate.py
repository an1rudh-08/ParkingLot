from src.services.Gate import Gate
from src.models.Vehicle import Vehicle
from src.models.Ticket import Ticket
from src.enums.GateType import GateType
from src.services.ParkingLot import ParkingLot
from src.strategies.PaymentProcessor import PaymentProcessor
from src.strategies.PricingStrategy import PricingStrategy
from datetime import datetime
from src.utils.ContextualLogging import ContextualLogging
import logging

class ExitGate(Gate): 

    def __init__(self, lot: ParkingLot, gate_id: int, pricing_strategy: PricingStrategy, payment_processor: PaymentProcessor): 
        super().__init__(lot, gate_id, GateType.EXIT)
        self.pricing_strategy = pricing_strategy
        self.payment_processor = payment_processor
        self.logger = ContextualLogging(logging.getLogger(__name__), {"gate_id": gate_id})

    def is_ticket_valid(self, vehicle: Vehicle, ticket : Ticket) -> bool: 
        return ticket.vehicle == vehicle and not ticket.is_paid
    
    def exit_vehicle(self, vehicle: Vehicle) -> bool: 
        ticket = self.lot.get_ticket_by_car(vehicle)
        if not ticket:
            self.logger.warning(f"No ticket found for vehicle {vehicle.plate_number}") 
            return False
        
        ticket.mark_exit(datetime.now())
        ticket.payable_amount = self.pricing_strategy.calculate_price(ticket)
        self.logger.info(f"Vehicle {vehicle.plate_number} exiting. Amount due: {ticket.payable_amount}")

        ticket.is_paid = self.payment_processor.process_payment(ticket, ticket.payable_amount, "sample_upi_id")
        if ticket.is_paid:
            self.lot.process_exit(ticket)
            self.logger.info(f"Payment successful. Vehicle {vehicle.plate_number} exited.")
            return True
        
        self.logger.error(f"Payment failed for vehicle {vehicle.plate_number}")
        return False

