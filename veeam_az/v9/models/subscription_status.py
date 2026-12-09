from enum import StrEnum


class SubscriptionStatus(StrEnum):
    ACTIVE = "Active"
    DISABLED = "Disabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
