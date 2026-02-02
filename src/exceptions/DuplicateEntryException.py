from .ParkingException  import ParkingException


class DuplicateEntryException(ParkingException):
    """Raised when attempting to add a duplicate entry."""
    def __init__(self, message="Duplicate entry found."):
        super().__init__(message)