from enum import StrEnum


class VnetRestorePointExpansion(StrEnum):
    ALL = "All"
    CHANGES = "Changes"
    NONE = "None"
    VBRBACKUP = "VbrBackup"

    def __str__(self) -> str:
        return str(self.value)
