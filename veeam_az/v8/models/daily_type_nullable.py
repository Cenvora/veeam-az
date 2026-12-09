from enum import StrEnum


class DailyTypeNullable(StrEnum):
    EVERYDAY = "Everyday"
    SELECTEDDAYS = "SelectedDays"
    UNKNOWN = "Unknown"
    WEEKDAYS = "WeekDays"

    def __str__(self) -> str:
        return str(self.value)
