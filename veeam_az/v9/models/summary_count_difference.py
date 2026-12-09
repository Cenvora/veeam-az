from enum import StrEnum


class SummaryCountDifference(StrEnum):
    DECREASED = "Decreased"
    INCREASED = "Increased"
    NOTCHANGED = "NotChanged"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
