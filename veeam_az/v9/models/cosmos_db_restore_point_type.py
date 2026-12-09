from enum import StrEnum


class CosmosDbRestorePointType(StrEnum):
    BACKUP = "Backup"
    CONTINUOUS = "Continuous"

    def __str__(self) -> str:
        return str(self.value)
