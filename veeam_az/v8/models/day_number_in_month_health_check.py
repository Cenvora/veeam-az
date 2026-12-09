from enum import StrEnum


class DayNumberInMonthHealthCheck(StrEnum):
    EVERYDAY = "EveryDay"
    EVERYSELECTEDDAY = "EverySelectedDay"
    FIRST = "First"
    FOURTH = "Fourth"
    LAST = "Last"
    ONDAY = "OnDay"
    SECOND = "Second"
    THIRD = "Third"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
