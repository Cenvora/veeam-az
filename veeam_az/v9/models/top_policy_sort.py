from enum import StrEnum


class TopPolicySort(StrEnum):
    PERCENTAGEASC = "PercentageAsc"
    PERCENTAGEDESC = "PercentageDesc"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
