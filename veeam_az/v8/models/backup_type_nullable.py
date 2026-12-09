from enum import StrEnum


class BackupTypeNullable(StrEnum):
    ALLSUBSCRIPTIONS = "AllSubscriptions"
    SELECTEDITEMS = "SelectedItems"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
