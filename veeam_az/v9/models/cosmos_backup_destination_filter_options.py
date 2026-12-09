from enum import StrEnum


class CosmosBackupDestinationFilterOptions(StrEnum):
    ARCHIVE = "Archive"
    AZUREBLOB = "AzureBlob"
    CONTINUOUSBACKUP = "ContinuousBackup"
    MANUALBACKUP = "ManualBackup"

    def __str__(self) -> str:
        return str(self.value)
