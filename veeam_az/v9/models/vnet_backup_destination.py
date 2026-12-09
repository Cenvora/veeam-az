from enum import StrEnum


class VnetBackupDestination(StrEnum):
    ALL = "All"
    AZUREBLOB = "AzureBlob"
    DATABASE = "Database"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
