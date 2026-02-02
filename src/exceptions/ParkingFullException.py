from .ParkingException import ParkingException

class ParkingFullException(ParkingException):
    
    """Raised when there are no spots available for a specific vehicle type."""
    def __init__(self, message="Parking is full for the requested vehicle type."):
        super().__init__(message)