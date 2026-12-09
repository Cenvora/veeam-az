from enum import StrEnum


class CosmosDbBackupDestinationFilterOptions(StrEnum):
    AZUREBLOB = "AzureBlob"
    MANUALBACKUP = "ManualBackup"

    def __str__(self) -> str:
        return str(self.value)
