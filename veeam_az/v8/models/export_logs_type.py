from enum import StrEnum


class ExportLogsType(StrEnum):
    BETWEENDATES = "BetweenDates"
    LASTDAYS = "LastDays"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
