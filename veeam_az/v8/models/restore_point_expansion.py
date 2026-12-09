from enum import StrEnum


class RestorePointExpansion(StrEnum):
    ALL = "All"
    NONE = "None"
    REPOSITORYNAME = "RepositoryName"
    STORAGETIER = "StorageTier"
    VBRBACKUP = "VbrBackup"
    VMSNAPSHOT = "VmSnapshot"

    def __str__(self) -> str:
        return str(self.value)
