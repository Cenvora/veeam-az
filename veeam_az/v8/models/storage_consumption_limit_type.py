from enum import StrEnum


class StorageConsumptionLimitType(StrEnum):
    GB = "GB"
    MB = "MB"
    TB = "TB"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
