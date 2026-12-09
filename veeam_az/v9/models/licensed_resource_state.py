from enum import StrEnum


class LicensedResourceState(StrEnum):
    EXCEEDED = "Exceeded"
    GRACED = "Graced"
    LICENSED = "Licensed"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
