from enum import StrEnum


class StorageAccountExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    SUBSCRIPTION = "Subscription"

    def __str__(self) -> str:
        return str(self.value)
