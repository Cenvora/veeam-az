from enum import StrEnum


class SubscriptionPermissionsState(StrEnum):
    AVAILABLEALL = "AvailableAll"
    AVAILABLESUBSET = "AvailableSubset"
    INSUFFICIENT = "Insufficient"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
