from enum import StrEnum


class PricePerMonthType(StrEnum):
    NOTAPPLICABLE = "NotApplicable"
    UNKNOWN = "Unknown"
    VALID = "Valid"

    def __str__(self) -> str:
        return str(self.value)
