class PaymentProcessor:
    def __init__(self):
        pass

    def process_payment(self, ticket, amount: float, payment_method: str) -> bool:
        # Simulate payment processing logic
        print(f"Processing payment of {amount} via {payment_method} for ticket of vehicle {ticket.vehicle.plate_number}")
        return True