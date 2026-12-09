from enum import StrEnum


class BackupDestinationFilterOptions(StrEnum):
    ARCHIVE = "Archive"
    AZUREBLOB = "AzureBlob"
    MANUALSNAPSHOT = "ManualSnapshot"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)
