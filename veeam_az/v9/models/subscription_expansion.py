from enum import StrEnum


class SubscriptionExpansion(StrEnum):
    ALL = "All"
    EXPIRINGAZUREACCOUNT = "ExpiringAzureAccount"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
