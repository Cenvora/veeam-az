from enum import StrEnum


class SubscriptionResourceProvidersState(StrEnum):
    AVAILABLEALL = "AvailableAll"
    INSUFFICIENT = "Insufficient"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
