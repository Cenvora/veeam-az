from enum import StrEnum


class RepositoryType(StrEnum):
    BACKUP = "Backup"
    UNKNOWN = "Unknown"
    VEEAMVAULT = "VeeamVault"

    def __str__(self) -> str:
        return str(self.value)
