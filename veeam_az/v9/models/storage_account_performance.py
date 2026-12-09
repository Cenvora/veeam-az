from enum import StrEnum


class StorageAccountPerformance(StrEnum):
    PREMIUM = "Premium"
    STANDARD = "Standard"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
