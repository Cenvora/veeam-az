from enum import StrEnum


class PeriodicallyType(StrEnum):
    CONTINUOUSLY = "Continuously"
    HOURS = "Hours"
    MINUTES = "Minutes"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
