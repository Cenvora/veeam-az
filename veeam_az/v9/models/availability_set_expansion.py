from enum import StrEnum


class AvailabilitySetExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    RESOURCEGROUP = "ResourceGroup"

    def __str__(self) -> str:
        return str(self.value)
