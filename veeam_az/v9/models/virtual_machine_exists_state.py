from enum import StrEnum


class VirtualMachineExistsState(StrEnum):
    ALL = "All"
    ONLYDELETED = "OnlyDeleted"
    ONLYEXISTS = "OnlyExists"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
