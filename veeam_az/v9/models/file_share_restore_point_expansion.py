from enum import StrEnum


class FileShareRestorePointExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    VBRBACKUP = "VbrBackup"

    def __str__(self) -> str:
        return str(self.value)
