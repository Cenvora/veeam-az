from enum import StrEnum


class DailyType(StrEnum):
    EVERYDAY = "Everyday"
    SELECTEDDAYS = "SelectedDays"
    UNKNOWN = "Unknown"
    WEEKDAYS = "WeekDays"

    def __str__(self) -> str:
        return str(self.value)
