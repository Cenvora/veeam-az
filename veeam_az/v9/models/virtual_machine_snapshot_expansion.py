from enum import StrEnum


class VirtualMachineSnapshotExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    RESTOREPOINT = "RestorePoint"

    def __str__(self) -> str:
        return str(self.value)
