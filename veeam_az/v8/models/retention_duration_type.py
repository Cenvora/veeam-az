from enum import StrEnum


class RetentionDurationType(StrEnum):
    DAYS = "Days"
    MONTHS = "Months"
    UNKNOWN = "Unknown"
    YEARS = "Years"

    def __str__(self) -> str:
        return str(self.value)
