from enum import StrEnum


class ReportPeriod(StrEnum):
    DAY = "Day"
    MONTH = "Month"
    UNKNOWN = "Unknown"
    WEEK = "Week"
    YEAR = "Year"

    def __str__(self) -> str:
        return str(self.value)
