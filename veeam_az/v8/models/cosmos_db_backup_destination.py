from enum import StrEnum


class CosmosDbBackupDestination(StrEnum):
    AZUREBLOB = "AzureBlob"
    MANUALBACKUP = "ManualBackup"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
