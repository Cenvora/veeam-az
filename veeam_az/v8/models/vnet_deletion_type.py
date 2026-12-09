from enum import StrEnum


class VnetDeletionType(StrEnum):
    ALL = "All"
    BACKUP = "Backup"
    BACKUPCOPY = "BackupCopy"

    def __str__(self) -> str:
        return str(self.value)
