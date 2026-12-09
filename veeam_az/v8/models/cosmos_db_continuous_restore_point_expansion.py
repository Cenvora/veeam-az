from enum import StrEnum


class CosmosDbContinuousRestorePointExpansion(StrEnum):
    NONE = "None"
    VBRBACKUP = "VbrBackup"

    def __str__(self) -> str:
        return str(self.value)
