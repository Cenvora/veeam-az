from enum import StrEnum


class FrequencyType(StrEnum):
    DAILY = "Daily"
    MONTHLY = "Monthly"
    PERIODICALLY = "Periodically"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
