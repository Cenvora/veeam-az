from enum import StrEnum


class SqlBackupDestination(StrEnum):
    AZUREBLOB = "AzureBlob"
    MANUALBACKUP = "ManualBackup"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
