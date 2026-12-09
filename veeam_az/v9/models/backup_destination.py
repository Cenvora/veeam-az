from enum import StrEnum


class BackupDestination(StrEnum):
    AZUREBLOB = "AzureBlob"
    MANUALSNAPSHOT = "ManualSnapshot"
    SNAPSHOT = "Snapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
