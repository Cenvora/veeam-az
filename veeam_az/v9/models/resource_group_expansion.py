from enum import StrEnum


class ResourceGroupExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    REGION = "Region"
    SUBSCRIPTION = "Subscription"

    def __str__(self) -> str:
        return str(self.value)
