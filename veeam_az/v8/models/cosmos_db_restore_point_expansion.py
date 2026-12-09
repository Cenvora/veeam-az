from enum import StrEnum


class CosmosDbRestorePointExpansion(StrEnum):
    NONE = "None"
    REPOSITORYNAME = "RepositoryName"
    RESTORABLERESOURCES = "RestorableResources"
    STORAGETIER = "StorageTier"
    VBRBACKUP = "VbrBackup"

    def __str__(self) -> str:
        return str(self.value)
