from enum import StrEnum


class SqlBackupDestinationFilterOptions(StrEnum):
    ARCHIVE = "Archive"
    AZUREBLOB = "AzureBlob"
    MANUALBACKUP = "ManualBackup"

    def __str__(self) -> str:
        return str(self.value)
