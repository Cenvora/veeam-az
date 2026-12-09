from enum import StrEnum


class CosmosDbEventsSort(StrEnum):
    EVENTTIMEASC = "EventTimeAsc"
    EVENTTIMEDESC = "EventTimeDesc"

    def __str__(self) -> str:
        return str(self.value)
