from enum import StrEnum


class DataRetrievalPriority(StrEnum):
    HIGH = "High"
    NORMAL = "Normal"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
