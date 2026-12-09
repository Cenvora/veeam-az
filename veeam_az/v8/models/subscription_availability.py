from enum import StrEnum


class SubscriptionAvailability(StrEnum):
    AVAILABLE = "Available"
    NOTAVAILABLE = "NotAvailable"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
