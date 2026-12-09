from enum import StrEnum


class ProtectedDataBackupTierNullable(StrEnum):
    ALL = "All"
    ARCHIVE = "Archive"
    NONARCHIVE = "NonArchive"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
