from enum import StrEnum


class FileSharePolicyBackupItemType(StrEnum):
    FILESHARE = "FileShare"
    RESOURCEGROUP = "ResourceGroup"
    STORAGEACCOUNT = "StorageAccount"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
