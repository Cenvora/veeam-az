from enum import StrEnum


class TopPolicySource(StrEnum):
    ARCHIVE = "Archive"
    BACKUP = "Backup"
    SNAPSHOT = "Snapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
